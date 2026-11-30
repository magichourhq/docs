import base64
import hashlib
from pathlib import Path

import restate

media = restate.Service("MagicHourMedia")


def read_recovered_image():
    image = Path(__file__).parent / "input" / "magic-hour-image.png"
    raw = image.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    print(f"MEDIA_FILE_READ {digest}", flush=True)
    return {"content_type": "image/png", "sha256": digest, "data": base64.b64encode(raw).decode("ascii")}


@media.handler()
async def recover(ctx: restate.Context) -> dict:
    return await ctx.run_typed("Read the recovered Magic Hour image", read_recovered_image)


app = restate.app([media])
