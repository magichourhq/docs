# Recover a Magic Hour texture in Defold

Make an editable Defold project from a completed Magic Hour image. The example saves the PNG in a sprite atlas that you can open and build with Defold.

Install [Defold](https://defold.com/download/) and the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases). Make sure `mh` is on your `PATH` and sign in with `mh login`.

From this folder, replace `COMPLETED_IMAGE_PROJECT_ID` with the ID of a project in your account with one completed PNG.

```bash
bash recover.sh COMPLETED_IMAGE_PROJECT_ID
```

Open the printed `game.project` in Defold and choose **Project → Build** to preview the sprite. To build for HTML5 from the terminal, use [Bob 1.14.1](https://github.com/defold/defold/releases/tag/1.14.1). The [Bob project builder manual](https://defold.com/manuals/bob/) lists the Java requirements.

```bash
cd defold-magic-hour-COMPLETED_IMAGE_PROJECT_ID
java -jar /absolute/path/to/bob.jar --platform wasm-web --archive --bundle-output web build bundle
```

The project ID is in the saved folder name. Open the same `game.project` again to keep editing the texture and sprite. Running the example with the same ID keeps the saved source and image.
