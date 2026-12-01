# Make an editable product card from a Magic Hour image

Open a completed Magic Hour image in a Fabric.js product card. Edit the text, save the canvas, and export a PNG.

Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases), Node.js with npm, Python 3, and tar. Sign in with `mh login`.

Run these commands from a new folder with `index.html` and `canvas.js`.

```sh
npm pack --ignore-scripts fabric@7.4.0 &&
  tar -xOf fabric-7.4.0.tgz package/dist/index.min.js > fabric.min.js &&
  mh image download COMPLETED_IMAGE_PROJECT_ID --output source.png &&
  python3 -m http.server --bind 127.0.0.1 8000
```

Use a completed project in your account with one PNG. Open `http://127.0.0.1:8000/` and select **Add image**. Edit the text on the card, then use **Save canvas** to download its editable JSON and **Export PNG** for the image. Use **Open canvas** to reopen that JSON later.
