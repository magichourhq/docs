# Recover a Magic Hour image in Griptape

Recover the PNG from a completed Magic Hour project. The Magic Hour CLI downloads it and a stock Griptape pipeline saves the original image bytes.

Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases) and sign in with `mh login`. Use Python 3.12 and [Griptape 1.13.0](https://github.com/griptape-ai/griptape/tree/v1.13.0).

```sh
python3 -m pip install 'griptape==1.13.0'
bash recover.sh COMPLETED_IMAGE_PROJECT_ID
```

Replace `COMPLETED_IMAGE_PROJECT_ID` with the ID of a completed project in your account with one PNG. Open the file named `magic-hour-<project-id>.png` in the current folder. Run it again with the same ID to reopen the saved file.
