# Review a Magic Hour image in Observable Framework

Recover a completed PNG by project ID. The local gallery displays the image and lets you download the original.

Install Node.js 24 with npm, Python 3, and the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases/tag/v0.0.16). Sign in with `mh login`.

From a fresh copy of this example, replace `COMPLETED_IMAGE_PROJECT_ID` with the ID of a project that produced one PNG.

```sh
mkdir -p output &&
  mh image download COMPLETED_IMAGE_PROJECT_ID --output output/magic-hour-image.png --timeout 60s &&
  npm ci &&
  OBSERVABLE_TELEMETRY_DISABLE=1 npm run build
```

Start the local gallery.

```sh
python3 -m http.server --bind 127.0.0.1 --directory dist 8000
```

Open [the local gallery](http://127.0.0.1:8000/) and choose **Download PNG**. Start the same server again to reopen the built gallery.
