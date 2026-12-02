# Open a completed Magic Hour video in Kdenlive

Recover a completed video and open its first 121 frames in an editable Kdenlive timeline.

Install the Magic Hour CLI on Linux and sign in with `mh login`. [Magic Hour CLI releases](https://github.com/magichourhq/magic-hour-cli/releases)

The launch command below needs a native Kdenlive executable on your PATH. If you download the AppImage, make it executable and replace the final `kdenlive` in the launch command with its quoted absolute path. [Kdenlive downloads](https://kdenlive.org/download/)

From the example folder, use a completed 854 × 480 MP4 at 24 fps with at least 121 frames.

```sh
mkdir -p videos &&
  mh video download COMPLETED_VIDEO_PROJECT_ID --output videos/Existing-Magic-Hour-video.mp4
```

Start Kdenlive with the supplied 854 × 480, 24 fps format in a fresh session.

```sh
session_dir=$(mktemp -d) &&
  mkdir -p "$session_dir/config" "$session_dir/cache" "$session_dir/data/kdenlive/profiles" &&
  cp magic-hour-854x480p24.profile "$session_dir/data/kdenlive/profiles/customprofile0" &&
  printf '[unmanaged]\ndefault_profile=%s\n' "$session_dir/data/kdenlive/profiles/customprofile0" > "$session_dir/config/kdenliverc" &&
  XDG_CONFIG_HOME="$session_dir/config" XDG_CACHE_HOME="$session_dir/cache" XDG_DATA_HOME="$session_dir/data" kdenlive
```

After the download succeeds, choose **File → Open** and select `Magic-Hour-Portable.kdenlive`. Select **Project Monitor** and press Space to play the timeline. Keep the project file and the `videos` folder together when you reopen the edit. [Kdenlive playback controls](https://docs.kdenlive.org/en/user_interface/menu/monitor_menu.html)
