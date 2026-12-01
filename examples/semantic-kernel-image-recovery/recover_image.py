import asyncio
from pathlib import Path
import sys

from semantic_kernel import Kernel
from semantic_kernel.functions import KernelArguments, kernel_function


class MagicHourMedia:
    @kernel_function(
        name="save_recovered_image",
        description="Save a PNG recovered from a completed Magic Hour project.",
    )
    def save_recovered_image(self, source_path: str, output_path: str) -> str:
        image = Path(source_path).read_bytes()
        if not image.startswith(b"\x89PNG\r\n\x1a\n"):
            raise ValueError("Expected a PNG recovered from Magic Hour.")
        output = Path(output_path)
        if output.is_file():
            if output.read_bytes() != image:
                raise FileExistsError(output)
        else:
            with output.open("xb") as saved:
                saved.write(image)
            output.chmod(0o600)
        return str(output)


async def main() -> None:
    source, output = sys.argv[1:]
    kernel = Kernel()
    kernel.add_plugin(MagicHourMedia(), plugin_name="MagicHour")
    result = await kernel.invoke(
        plugin_name="MagicHour",
        function_name="save_recovered_image",
        arguments=KernelArguments(source_path=source, output_path=output),
    )
    if result is None or result.value != str(Path(output)):
        raise RuntimeError("Semantic Kernel did not return the saved PNG.")
    print(result.value)


if __name__ == "__main__":
    asyncio.run(main())
