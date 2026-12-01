# Use a Magic Hour image in Ren’Py

Open a completed Magic Hour PNG as the illustration in an editable Ren’Py scene.

Install Ren’Py and the Magic Hour CLI, then sign in with `mh login`. [Ren’Py downloads](https://www.renpy.org/latest.html), [Magic Hour CLI releases](https://github.com/magichourhq/magic-hour-cli/releases)

From this example folder, run these commands with the ID of a completed PNG project in your account.

```sh
mkdir -p game/images &&
  mh image download COMPLETED_IMAGE_PROJECT_ID --output game/images/magic-hour-source.png
```

Set the Ren’Py launcher’s projects directory to this folder’s parent. Select this folder’s project and choose **Launch Project**. Advance through the two dialogue screens.

Edit `game/script.rpy` and launch the same project again to continue working with the saved illustration. [Ren’Py launcher guide](https://www.renpy.org/doc/html/quickstart.html#the-ren-py-launcher)
