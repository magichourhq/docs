# Create two previews from a Magic Hour image with Ray

Retrieve the PNG from a completed Magic Hour project. Two Ray actors render 160 × 160 and 320 × 320 previews. The Ray container runs offline and receives only the image and output directory.

Use Linux ARM64 with Docker and Python 3.12. From the root of this repository, build the local renderer.

```sh
docker build --platform linux/arm64 -t magic-hour-ray-preview:2.60.0 examples/ray-image-recovery
```

Choose a completed Magic Hour image project with one PNG. Store the API key in a regular file outside this repository. The file must be owned by your user with permissions `0600`.

```sh
export MAGIC_HOUR_API_KEY_FILE='/absolute/path/to/private/key-file'
bash examples/ray-image-recovery/recover_previews.sh '<completed-image-project-id>'
```

Open both printed PNGs. To reopen the same project, unset `MAGIC_HOUR_API_KEY_FILE` and run the same command with the same project ID. The original image and previews are saved in that project's local directory.
