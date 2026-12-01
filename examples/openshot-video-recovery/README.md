# Edit a completed Magic Hour video in OpenShot

Open a completed Magic Hour video as an editable four-second excerpt with a fade at each end.

Install OpenShot 4.1.1 and the Magic Hour CLI, then sign in with `mh login`. [OpenShot downloads](https://www.openshot.org/download/), [Magic Hour CLI releases](https://github.com/magichourhq/magic-hour-cli/releases)

From the folder with `Magic-Hour-Faded-Excerpt.osp`, use the ID of a completed 854 × 480 MP4 project in your account with 24 fps and 121 frames.

```sh
mkdir -p videos &&
  mh video download COMPLETED_VIDEO_PROJECT_ID --output videos/Magic-Hour-Footage.mp4
```

After the download succeeds, open `Magic-Hour-Faded-Excerpt.osp` in OpenShot. The media is linked from the `videos` folder. Select **Export Video** to save the excerpt as an MP4. Keep the project file and the `videos` folder together when you move or reopen the edit. [OpenShot user guide](https://www.openshot.org/user-guide/quickstart.html)
