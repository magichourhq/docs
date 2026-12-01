from pathlib import Path
import subprocess
import sys


if not Path("output/magic-hour-image.png").is_file():
    helper = Path(__file__).resolve().parents[1] / "bentoml" / "recover_magic_hour.py"
    subprocess.run([sys.executable, str(helper)], check=True)
