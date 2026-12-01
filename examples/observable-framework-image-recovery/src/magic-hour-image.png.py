from pathlib import Path
import sys

source = Path(__file__).resolve().parent.parent / "output" / "magic-hour-image.png"
sys.stdout.buffer.write(source.read_bytes())
