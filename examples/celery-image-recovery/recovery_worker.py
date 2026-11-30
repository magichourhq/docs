import hashlib
import json
from pathlib import Path

from celery import Celery

from recover_magic_hour import recover


root = Path(__file__).resolve().parent
queue = root / "queue"
results = root / "results"
for directory in (queue, results):
    directory.mkdir(mode=0o700, exist_ok=True)

app = Celery("magic_hour_recovery", broker="filesystem://", backend=f"file://{results}")
app.conf.update(
    broker_transport_options={"data_folder_in": str(queue), "data_folder_out": str(queue)},
    worker_enable_remote_control=False,
    task_default_queue="magic_hour_recovery",
)


@app.task(name="magic_hour.recover_image")
def recover_image():
    try:
        recover()
    except Exception as error:
        raise RuntimeError(f"Magic Hour recovery stopped: {type(error).__name__}") from None
    output = root / "output" / "magic-hour-image.png"
    with output.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    return {
        "sha256": digest,
        "bytes": output.stat().st_size,
        "output": str(output.relative_to(root)),
    }


if __name__ == "__main__":
    result = recover_image.delay()
    data = result.get(timeout=55)
    print(json.dumps({"id": result.id, "status": result.state, **data}))
