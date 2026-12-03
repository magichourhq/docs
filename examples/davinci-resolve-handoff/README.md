# Hand off a Magic Hour shot to DaVinci Resolve

Bring one finished Magic Hour shot into an editable Resolve timeline. The handoff keeps the original video, cut points, review note and project ID together.

Offline checks cover the FCPXML 1.9 schema and frame selection. Resolve import and round-trip verification are pending.

Use a local, video-only MP4 or MOV at exactly 24 fps. The source must be progressive, use square pixels and have continuous frame timestamps starting at zero. You’ll need Python 3.10+ and `ffprobe` on your PATH. If you already have the video, start with that copy.

```bash
mh video download COMPLETED_VIDEO_PROJECT_ID --output original.mp4
python3 export_resolve.py original.mp4 resolve-handoff \
  --asset-id COMPLETED_VIDEO_PROJECT_ID \
  --source-in 0 --frames 24 --record-in 01:00:00:00 \
  --note "Review the opening frame."
```

The example selects the first 24 frames. Set `--source-in` to the first frame you want, counting from zero. Set `--frames` to the length of the cut. If you want the note later in the cut, set `--note-at` to the number of frames from the cut’s start. Use a new output folder.

The exporter runs offline after the download. It writes `handoff.fcpxml` and `handoff.json`. The XML links to the original file by local path. Keep that file in place, or rerun the export with its new path. The JSON records the project ID, source file hash, source and timeline timecodes, and review note. An out timecode marks the frame immediately after the cut.

## Import and replace the shot

1. Open a clean 24 fps project in Resolve. On the Edit page, choose **File → Import → Timeline** and open `handoff.fcpxml`. Import the associated media. If Resolve asks you to relink, select the original file. [Resolve import guide](https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Colorist-Guide.pdf#page=170)
2. Check the first and last included frames against the JSON. Keep the JSON with the XML so the notes and project ID stay available across handoffs.
3. To swap the shot, duplicate the working timeline and keep the original media. Export the replacement with its own project ID, the intended source in, and the same timeline in and frame count. Overwrite the shot in the duplicate and check the frames on both sides of the edit.
4. For handback, export the edited timeline as FCPXML and render a review movie to a new file. Share those files with the original and replacement handoff receipts through your project’s approved channel. Reimport the returned XML into a clean project before passing it on.
