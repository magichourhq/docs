import hashlib
from pathlib import Path

import dramatiq
from dramatiq.brokers.redis import RedisBroker
from dramatiq.results import Results
from dramatiq.results.backends import RedisBackend
from redis import Redis

from recover_magic_hour import recover


root = Path(__file__).resolve().parent
client = Redis(unix_socket_path=str(root / "redis" / "broker.sock"))
backend = RedisBackend(client=client)
broker = RedisBroker(client=client, namespace="magic-hour-recovery")
broker.add_middleware(Results(backend=backend))
dramatiq.set_broker(broker)


@dramatiq.actor(queue_name="magic-hour-recovery", max_retries=0, store_results=True)
def recover_image():
    try:
        recover()
    except Exception as error:
        raise RuntimeError(f"Magic Hour recovery stopped: {type(error).__name__}") from None
    output = root / "output" / "magic-hour-image.png"
    with output.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    return {"output": str(output.relative_to(root)), "sha256": digest, "bytes": output.stat().st_size}
