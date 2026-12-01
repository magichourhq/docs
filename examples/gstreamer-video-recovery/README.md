# Convert a Magic Hour video to WebM in GStreamer

Download a completed video with the Magic Hour CLI. GStreamer decodes it and saves a video-only VP8 WebM.

Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases) and sign in with `mh login`. Use [GStreamer](https://gstreamer.freedesktop.org/documentation/installing/index.html) with its command-line tools, MP4 and H.264 decoding, and the VP8/WebM plugins.

In a new folder with `transcode.sh`, run:

```sh
mh video download COMPLETED_VIDEO_PROJECT_ID --output magic-hour-source.mp4 &&
  bash transcode.sh magic-hour-source.mp4 magic-hour-video.webm
```

Use the ID of a completed project in your account with one MP4. Open `magic-hour-video.webm`. Keep the source MP4 to convert it again without needing to download it again.
