import hashlib
import json
import os
from pathlib import Path

from dbos import DBOS, SetWorkflowID

from recover_magic_hour import recover


@DBOS.step(retries_allowed=False)
def retrieve_completed_image() -> str:
    output = Path("output/magic-hour-image.png")
    # An interrupted attempt needs reconciliation before another project read.
    Path("project-read-started").touch(mode=0o600, exist_ok=False)
    try:
        recover()
    except Exception as error:
        raise RuntimeError(f"Magic Hour image recovery stopped ({type(error).__name__})") from None
    return str(output)


@DBOS.step()
def read_image(path: str) -> dict:
    with Path(path).open("rb") as image:
        if image.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError("The recovered file is not a PNG")
        image.seek(0)
        return {"path": path, "sha256": hashlib.file_digest(image, "sha256").hexdigest(),
                "bytes": os.fstat(image.fileno()).st_size}


@DBOS.workflow()
def recover_completed_image(project_id: str) -> dict:
    return {"project_id": project_id, **read_image(retrieve_completed_image())}


if __name__ == "__main__":
    os.umask(0o077)
    project = os.environ["MAGIC_HOUR_IMAGE_PROJECT_ID"]
    DBOS(config={"name": "magic-hour-api-image-recovery", "application_version": "0.1.0",
                 "system_database_url": "sqlite:///magic_hour_api_image_recovery.sqlite"})
    DBOS.launch()
    try:
        with SetWorkflowID(f"magic-hour-image-{project}"):
            print(json.dumps(recover_completed_image(project)))
    finally:
        DBOS.destroy()
