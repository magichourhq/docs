# Open a completed Magic Hour video in Video.js

Recover your original video and play it in a local Video.js player.

Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases), Node.js with npm, and Python 3. Sign in with `mh login`.

Run these commands from a new folder with `index.html`.

```sh
npm install --ignore-scripts video.js@8.24.1 &&
  cp node_modules/video.js/dist/video.min.js node_modules/video.js/dist/video-js.min.css . &&
  mh video download COMPLETED_VIDEO_PROJECT_ID --output original-Magic-Hour-video.mp4 &&
  python3 -m http.server --bind 127.0.0.1 8000
```

Use a completed project in your account with one MP4. Open `http://127.0.0.1:8000/` in your browser and press Play. The project video and player assets are served from that folder on your machine.
