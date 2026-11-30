import argparse
import asyncio
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
import hashlib
import json
import os
from pathlib import Path

from temporalio import activity, workflow
from temporalio.client import Client
from temporalio.common import RetryPolicy, WorkflowIDReusePolicy
from temporalio.worker import Worker


@activity.defn
def retrieve_magic_hour_image(project_id: str) -> dict:
    from recover_magic_hour import recover

    if project_id != os.environ["MAGIC_HOUR_IMAGE_PROJECT_ID"]:
        raise ValueError("The requested project is outside this workflow's scope")
    Path("project-read-started").touch(mode=0o600, exist_ok=False)
    try:
        recover()
    except Exception as error:
        raise RuntimeError(f"Magic Hour recovery stopped ({type(error).__name__})") from None
    output = Path("output/magic-hour-image.png")
    with output.open("rb") as image:
        return {"project_id": project_id, "path": str(output),
                "bytes": os.fstat(image.fileno()).st_size,
                "sha256": hashlib.file_digest(image, "sha256").hexdigest()}


@workflow.defn
class MagicHourImageRecovery:
    @workflow.run
    async def run(self, project_id: str) -> dict:
        return await workflow.execute_activity(
            "retrieve_magic_hour_image", project_id, result_type=dict,
            start_to_close_timeout=timedelta(seconds=55),
            retry_policy=RetryPolicy(maximum_attempts=1),
        )


async def main():
    parser = argparse.ArgumentParser(description="Recover one completed Magic Hour PNG through Temporal.")
    parser.add_argument("operation", choices=["run", "result"])
    parser.add_argument("address")
    parser.add_argument("project_id")
    args = parser.parse_args()
    client = await Client.connect(args.address)
    workflow_id = f"magic-hour-image-{args.project_id}"
    if args.operation == "result":
        handle = client.get_workflow_handle(workflow_id)
        payload = await handle.result()
        run_id = (await handle.describe()).run_id
    else:
        queue = "magic-hour-image-recovery"
        with ThreadPoolExecutor(max_workers=1) as pool:
            async with Worker(
                client, task_queue=queue, workflows=[MagicHourImageRecovery],
                activities=[retrieve_magic_hour_image], activity_executor=pool,
                max_concurrent_activities=1,
            ):
                handle = await client.start_workflow(
                    MagicHourImageRecovery.run, args.project_id, id=workflow_id, task_queue=queue,
                    id_reuse_policy=WorkflowIDReusePolicy.REJECT_DUPLICATE,
                    execution_timeout=timedelta(seconds=70),
                )
                payload = await handle.result()
                run_id = (await handle.describe()).run_id
    print(json.dumps({"workflow_id": workflow_id, "run_id": run_id, "output": payload}))


if __name__ == "__main__":
    os.umask(0o077)
    asyncio.run(main())
