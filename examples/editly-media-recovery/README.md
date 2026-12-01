# Render completed Magic Hour media with Editly

Combine a completed Magic Hour image and video in an editable 640 × 360 composition. The still fades into the first two seconds of the video.

Install Node.js 22, FFmpeg and ffprobe, and the platform dependencies for Editly. Sign in to the Magic Hour CLI with `mh login`. [Editly 0.14.2 setup](https://github.com/mifi/editly/tree/v0.14.2), [Magic Hour CLI releases](https://github.com/magichourhq/magic-hour-cli/releases)

From the folder with `composition.json`, use the IDs of a completed PNG and a completed 640 × 360 H.264 MP4 in your account. Choose a 30 fps clip with at least two seconds of footage.

```sh
mkdir -p inputs output &&
  mh image download COMPLETED_IMAGE_PROJECT_ID --output inputs/Magic-Hour-source.png &&
  mh video download COMPLETED_VIDEO_PROJECT_ID --output inputs/Magic-Hour-motion.mp4 &&
  npx --yes editly@0.14.2 composition.json
```

On headless Linux, run Editly inside an Xvfb session. Open `output/magic-hour-editly-composition.mp4` to view the render. Edit `composition.json` and run Editly again with the saved inputs to change the timing or transition.
