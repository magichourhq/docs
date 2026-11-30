import argparse
import hashlib
import json
from pathlib import Path

from redis import Redis
from rq import Queue
from rq.job import Job
from rq.serializers import JSONSerializer

QUEUE_NAME = "magic-hour-media"


def recover():
    source = Path("output/magic-hour-image.png")
    destination = Path("output/magic-hour-rq-recovered.png")
    raw = source.read_bytes()
    if not raw.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("Expected a saved PNG")
    destination.parent.mkdir(exist_ok=True)
    with destination.open("xb") as output:
        output.write(raw)
    return {"path": str(destination), "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Queue or read back a saved Magic Hour image recovery job.")
    parser.add_argument("action", choices=("enqueue", "result"))
    parser.add_argument("job_id")
    args = parser.parse_args()
    connection = Redis.from_url(f"unix://{Path('redis.sock').resolve()}")
    if args.action == "enqueue":
        queue = Queue(QUEUE_NAME, connection=connection, serializer=JSONSerializer)
        job = queue.enqueue(
            "recover_media.recover",
            job_id=args.job_id,
            unique=True,
            job_timeout=30,
            result_ttl=86400,
        )
        print(json.dumps({"job_id": job.id, "status": job.get_status(refresh=True).value}))
    else:
        job = Job.fetch(args.job_id, connection=connection, serializer=JSONSerializer)
        print(json.dumps({"job_id": job.id, "status": job.get_status(refresh=True).value,
                          "result": job.return_value(refresh=True)}))
