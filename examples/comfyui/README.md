# Make a video in ComfyUI

Download a workflow with **Download raw file** on GitHub, then drag the JSON onto an empty ComfyUI canvas. Both graphs start with the Magic Hour node muted. Running that node uploads your inputs to Magic Hour and spends credits.

| Workflow                                    | Choose your inputs                                                                                 | Initial settings               |
| ------------------------------------------- | -------------------------------------------------------------------------------------------------- | ------------------------------ |
| [Animate an image](animate-image.json)      | Load a single image. Optionally describe the motion in the prompt.                                 | 5 seconds, 480p, default model |
| [Make a portrait speak](talking-photo.json) | Load a clear portrait and a speech recording. Use a face and voice you have permission to animate. | Realistic mode, seconds 0–5    |

## Set up once

1. Use a ComfyUI release that includes **Save Video**. In Manager, install [Magic Hour by magichour](https://registry.comfy.org/nodes/magic-hour) version `0.1.0`. With Comfy CLI, use `comfy node install magic-hour@0.1.0`.
2. [Create a Magic Hour API key](https://magichour.ai/developer?tab=api-keys). Set `MAGIC_HOUR_API_KEY` in the environment that starts ComfyUI, then restart it. Keep the key out of the graph and notes.

## Run once

1. Check the selected files before unmuting. For Talking Photo, set `end_seconds` within the recording. Zero uses the available audio up to 60 seconds.
2. Review the [video rates](https://docs.magichour.ai/api-reference/models) for your settings. The default animation model depends on your account. Talking Photo uses the plan's default resolution.
3. Select just the muted Magic Hour node. Use [Ctrl+M](https://docs.comfy.org/interface/shortcuts) to unmute it and queue one run.
4. Open the MP4 in `ComfyUI/output/video/`. Watch the full clip. Check motion and framing for animation, or listen and check lip timing and likeness for a portrait.

The Magic Hour node downloads its own copy into `ComfyUI/output/magic_hour/` before **Save Video** runs. If saving fails, check that folder first. If a run times out, check your [video projects](https://docs.magichour.ai/api-reference/video-projects/list-video-projects) before queuing again. A new run can charge again.
