# Recover a completed Magic Hour image with PocketFlow

This example runs a PocketFlow node that retrieves the PNG from a completed Magic Hour image project and saves it locally. Running it again with the same project ID returns the saved file without calling the API again.

## Run the flow

Use Linux and Python 3.12. From the root of this repository, create a virtual environment and install the example's dependency.

```sh
python3.12 -m venv .venv
.venv/bin/pip install -r examples/pocketflow-image-recovery/requirements.txt
```

Choose a completed project with one PNG in your Magic Hour account. Store your API key in a regular file outside this repository, owned by your user with permissions `0600`. Set only the file path in the environment.

```sh
export MAGIC_HOUR_API_KEY_FILE='/path/to/private/key-file'
.venv/bin/python examples/pocketflow-image-recovery/recover_image.py '<completed-image-project-id>'
```

Open the PNG at the printed path. To reopen the same file without an API key, unset `MAGIC_HOUR_API_KEY_FILE` and run the command again with the same project ID from the same directory.
