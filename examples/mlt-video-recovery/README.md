# Trim a Magic Hour video in MLT

Retrieve a completed video with the Magic Hour CLI and trim it using an editable MLT timeline.

Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases/tag/v0.0.16) and [MLT 7.22.0](https://github.com/mltframework/mlt/releases/tag/v7.22.0) with its FFmpeg module and H.264 support. Sign in with `mh login`.

In a new folder with `Magic-Hour-editable.mlt`, run:

```sh
mh video download COMPLETED_VIDEO_PROJECT_ID --output Existing-Magic-Hour-video.mp4 &&
melt Magic-Hour-editable.mlt -consumer avformat:Magic-Hour-trimmed.mp4 vcodec=libx264 acodec=aac real_time=-1
```

Use a completed project with one MP4 that is at least four seconds long. Use the ID of the saved project. The MLT timeline starts at one second and keeps three seconds at 24 fps. Open `Magic-Hour-trimmed.mp4`. The saved timeline and source stay in the same folder for later edits.
