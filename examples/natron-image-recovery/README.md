# Recover a Magic Hour image in Natron

Use an existing completed PNG project to start an editable Natron composite. The recovery command downloads the image with the Magic Hour CLI and renders frame 1 with Natron. It uses the saved project ID and makes no generation request.

Install Python 3, the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli#installation), and [Natron 2.6 with Python project support](https://natron.readthedocs.io/en/rb-2.6/devel/python-projects.html). Sign in to the Magic Hour CLI using its normal setup before running this command. Keep both Python source files together.

```sh
python3 recover.py PROJECT_ID ./my-composite --renderer /path/to/NatronRenderer
```

Choose a new private output directory. Open `my-composite/magic-hour-composite.py` in Natron to edit the node graph. Keep `magic-hour-source.png` beside it if you move the folder. To render the saved composite again from the local image, run:

```sh
NatronRenderer --no-settings ./my-composite/magic-hour-composite.py 1
```

Verified with Magic Hour CLI 0.0.16 and Natron 2.6 on Linux ARM64. The CLI recovered a completed PNG. Natron rendered the editable project, then reopened it from a different folder and produced the same 640 × 640 image.
