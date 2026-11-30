import hashlib
from pathlib import Path

from huey import SqliteHuey

from recover_magic_hour import recover


root = Path(__file__).resolve().parent
huey = SqliteHuey("magic-hour-recovery", filename=str(root / "recovery.sqlite3"))


@huey.task()
def recover_image():
    try:
        recover()
    except Exception as error:
        raise RuntimeError(f"Magic Hour recovery stopped: {type(error).__name__}") from None
    output = root / "output" / "magic-hour-image.png"
    with output.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    return {"output": str(output.relative_to(root)), "sha256": digest, "bytes": output.stat().st_size}
