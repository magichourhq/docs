# Trim a completed Magic Hour video in Shotcut

Open a completed Magic Hour video in an editable two-second Shotcut timeline.

Install [Shotcut](https://shotcut.org/download/) and the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases). Sign in with `mh login`.

From the folder with `Magic-Hour-Shotcut-Trim.mlt`, run this command.

```sh
mh video download COMPLETED_VIDEO_PROJECT_ID --output Existing-Magic-Hour-video.mp4
```

Use a completed project in your account with one 854 × 480 MP4 at 24 fps and 121 frames. After the download succeeds, open `Magic-Hour-Shotcut-Trim.mlt` in Shotcut. The media is already linked beside the project. The timeline uses frames 36 through 83, starting at 1.5 seconds. Use Shotcut’s Export to save the edit.
