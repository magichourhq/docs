# Recover a Magic Hour image in Godot

Turn a completed Magic Hour PNG project into an editable Godot scene. The scene embeds the image, so you can reopen it offline and keep editing.

Install Godot 4 and the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases) on Linux or macOS. Make sure `godot` and `mh` are on your `PATH`. If needed, sign in with `mh login` before running the example.

From this folder, replace `COMPLETED_IMAGE_PROJECT_ID` with the ID of a completed image project in your account with one PNG result.

```bash
bash recover.sh COMPLETED_IMAGE_PROJECT_ID
godot --editor --path . magic-hour-COMPLETED_IMAGE_PROJECT_ID.scn
```

Select the **Image** node to edit the texture and its layout. Press **F6** to run the scene. The root node's metadata retains the Magic Hour project ID.

You can close and reopen the same scene with the second command. Running `recover.sh` again with the same ID keeps the saved scene and uses no generation credits.
