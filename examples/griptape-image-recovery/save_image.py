from pathlib import Path
import struct
import sys

from griptape.artifacts import ImageArtifact
from griptape.structures import Pipeline
from griptape.tasks import CodeExecutionTask
from griptape.tools import BaseTool
from griptape.utils.decorators import activity
from schema import Schema


class MagicHourMediaTool(BaseTool):
    @activity({
        "description": "Load the PNG recovered from a completed Magic Hour project.",
        "schema": Schema({"source_path": str}),
    })
    def recover_image(self, source_path: str) -> ImageArtifact:
        data = Path(source_path).read_bytes()
        if data[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" or len(data) < 24:
            raise ValueError("The recovered image is not a PNG.")
        width, height = struct.unpack(">II", data[16:24])
        return ImageArtifact(data, format="png", width=width, height=height)


def main() -> None:
    source, destination = sys.argv[1:]
    tool = MagicHourMediaTool(install_dependencies_on_init=False)
    pipeline = Pipeline()
    pipeline.add_task(CodeExecutionTask(
        on_run=lambda task: tool.recover_image({"values": {"source_path": task.input.value}})
    ))
    image = pipeline.run(source).output
    if not isinstance(image, ImageArtifact):
        raise RuntimeError("The Griptape pipeline did not return an image.")
    with Path(destination).open("xb") as output:
        output.write(image.to_bytes())


if __name__ == "__main__":
    main()
