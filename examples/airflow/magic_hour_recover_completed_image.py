from pathlib import Path
import socket

import pendulum
from airflow.sdk import dag, task


@dag(
    dag_id="magic_hour_recover_completed_image",
    schedule=None,
    catchup=False,
    is_paused_upon_creation=False,
    start_date=pendulum.datetime(2026, 11, 1, tz="UTC"),
    default_args={"retries": 0},
)
def magic_hour_recover_completed_image():
    @task(task_id="recover_completed_image", do_xcom_push=False)
    def recover_completed_image():
        with socket.socket(socket.AF_UNIX, socket.SOCK_STREAM) as peer:
            peer.settimeout(70)
            peer.connect("/task/exchange/recover.sock")
            peer.sendall(b"GET\n")
            with peer.makefile("rb") as response:
                status = response.readline(5)
            if status != b"OK\n":
                raise RuntimeError("The private Magic Hour request failed")

        output = Path("/task/output/magic-hour-image.png")
        with output.open("rb") as image:
            if image.read(8) != b"\x89PNG\r\n\x1a\n":
                raise ValueError("The recovered Magic Hour output is not a PNG")

    recover_completed_image()


magic_hour_recover_completed_image()
