import argparse
import json
from uuid import UUID

from recovery_queue import huey, recover_image


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Recover an existing Magic Hour image.")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("submit")
    result = commands.add_parser("result")
    result.add_argument("job_id", type=UUID)
    args = parser.parse_args()
    if args.action == "submit":
        print(json.dumps({"job_id": recover_image().id}))
    else:
        job_id = str(args.job_id)
        data = huey.result(job_id, blocking=True, timeout=35, preserve=True)
        print(json.dumps({"job_id": job_id, **data}))
