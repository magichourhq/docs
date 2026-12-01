# Package a completed Magic Hour video with OpenTimelineIO

Recover a completed Magic Hour video and bundle it with an editable two-shot timeline.

Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases), sign in with `mh login`, and install OpenTimelineIO 0.18.1 in your Python environment. Use the standard `zip` command to make the archive.

```sh
python3 -m pip install 'OpenTimelineIO==0.18.1'
```

Run the commands from a new folder with `version.txt` and `content.otio`. Use a completed project in your account with one 854 × 480 MP4 at 24 fps and 121 frames.

```sh
mkdir -p media
mh video download COMPLETED_VIDEO_PROJECT_ID --output media/original-Magic-Hour-video.mp4 &&
  zip -q -X Magic-Hour-two-shot.otioz version.txt content.otio media/original-Magic-Hour-video.mp4 &&
  python3 -c 'import opentimelineio as otio; print(otio.adapters.read_from_file("Magic-Hour-two-shot.otioz").duration())'
```

Keep the `Magic-Hour-two-shot.otioz` file. It contains the timeline and one copy of the original MP4. OpenTimelineIO reads it as a 60-frame timeline at 24 fps, with cuts starting at source frames 0 and 72.
