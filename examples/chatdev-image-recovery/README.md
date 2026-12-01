# Recover a Magic Hour image in ChatDev

Copy a completed Magic Hour PNG through a stock ChatDev workflow. The Magic Hour CLI handles the account and downloads the image. ChatDev saves the PNG without a model call.

Install [ChatDev 2.2.0](https://github.com/OpenBMB/ChatDev/releases/tag/v2.2.0) so `python3` can import `runtime.sdk`. Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases), put `mh` on your `PATH` and sign in with `mh login`.

From this folder, replace `COMPLETED_IMAGE_PROJECT_ID` with the ID of an image project in your account with one completed PNG.

```bash
bash recover.sh COMPLETED_IMAGE_PROJECT_ID
```

Open `magic-hour-COMPLETED_IMAGE_PROJECT_ID.png` in your image viewer. It keeps the original bytes and can be reopened offline. Running the command again with the same ID keeps the saved file.
