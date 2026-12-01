import argparse
import asyncio
import hashlib
import json
from pathlib import Path

from taskiq.serializers import JSONSerializer
from taskiq_redis import RedisAsyncResultBackend, RedisStreamBroker

redis_url = f"unix://{Path('redis.sock').resolve()}?db=0"
broker = RedisStreamBroker(
    redis_url, queue_name="magic-hour-images", consumer_group_name="magic-hour"
).with_serializer(JSONSerializer()).with_result_backend(
    RedisAsyncResultBackend(redis_url, result_ex_time=86400, serializer=JSONSerializer())
)


@broker.task
async def index_image(project_id: str) -> dict[str, str | int]:
    image = Path("output/magic-hour-image.png")
    raw = image.read_bytes()
    if not raw.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("Expected a saved Magic Hour PNG")
    return {
        "project_id": project_id,
        "path": str(image),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
    }


async def main() -> None:
    parser = argparse.ArgumentParser(description="Queue or reopen a Magic Hour image in Taskiq.")
    parser.add_argument("action", choices=("enqueue", "result"))
    parser.add_argument("reference", help="Project ID for enqueue, or Taskiq task ID for result")
    args = parser.parse_args()

    await broker.startup()
    try:
        if args.action == "enqueue":
            task = await index_image.kiq(args.reference)
            task_id = task.task_id
            print(json.dumps({"task_id": task_id}), flush=True)
            result = await task.wait_result(timeout=45)
        else:
            task_id = args.reference
            if not await broker.result_backend.is_result_ready(task_id):
                raise SystemExit("Task result is not available")
            result = await broker.result_backend.get_result(task_id)
        if result.is_err:
            raise SystemExit("Taskiq could not read the image")
        print(json.dumps({"task_id": task_id, "result": result.return_value}))
    finally:
        await broker.shutdown()


if __name__ == "__main__":
    asyncio.run(main())
