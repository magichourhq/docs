import asyncio
import http.client
from pathlib import Path

import chainlit as cl

from recover_magic_hour import recover

PROMPT = "Show the completed Magic Hour image"
SOURCE = Path("output/magic-hour-image.png")
retrieval_lock = asyncio.Lock()


@cl.on_message
async def show_completed_image(message: cl.Message):
    if message.content.strip().casefold() != PROMPT.casefold():
        await cl.Message(content=f"Send “{PROMPT}” to open the preview.").send()
        return

    try:
        async with retrieval_lock:
            if not SOURCE.exists():
                await asyncio.to_thread(recover)
    except (OSError, ValueError, KeyError, http.client.HTTPException):
        await cl.Message(content="Couldn't load the completed Magic Hour image.").send()
        return

    image = cl.Image(name="Completed Magic Hour image", path=str(SOURCE.resolve()), display="inline")
    await cl.Message(content="Here is the completed Magic Hour image.", elements=[image]).send()
