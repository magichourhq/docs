import os
from pathlib import Path
import socket
import struct
import sys

from recover_magic_hour import recover


def main():
    os.umask(0o077)
    exchange = Path("exchange")
    exchange.mkdir(mode=0o700, exist_ok=True)
    mode = exchange.lstat()
    if not exchange.is_dir() or exchange.is_symlink() or mode.st_uid != os.getuid() or mode.st_mode & 0o777 != 0o700:
        raise ValueError("Airflow exchange directory is not private")
    address = exchange / "recover.sock"

    with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as listener:
        listener.bind(str(address))
        try:
            listener.listen(1)
            listener.settimeout(100)
            peer, _ = listener.accept()
            with peer:
                peer.settimeout(5)
                credentials = peer.getsockopt(socket.SOL_SOCKET, socket.SO_PEERCRED, struct.calcsize("3i"))
                _, uid, _ = struct.unpack("3i", credentials)
                with peer.makefile("rb") as request:
                    operation = request.readline(5)
                if uid != os.getuid() or operation != b"GET\n":
                    raise ValueError("Unrecognized Airflow recovery request")
                try:
                    recover()
                except Exception:
                    peer.sendall(b"ERR\n")
                    raise
                peer.sendall(b"OK\n")
        finally:
            address.unlink()


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Airflow project recovery stopped: {type(error).__name__}", file=sys.stderr)
        sys.exit(1)
