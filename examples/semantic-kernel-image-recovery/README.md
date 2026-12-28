# Recover a Magic Hour image in Semantic Kernel

Download a completed Magic Hour image and save it through a Python Semantic Kernel plugin.

Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases) and sign in with `mh login`. Use Python 3.12 and [Semantic Kernel 1.47.0](https://pypi.org/project/semantic-kernel/1.47.0/).

In a new folder with `recover_image.py`, run:

```sh
python3 -m pip install 'semantic-kernel==1.47.0'
project_id=COMPLETED_IMAGE_PROJECT_ID
source="magic-hour-${project_id}.source.png"
output="magic-hour-${project_id}.png"
(
  umask 077 &&
    mh image download "$project_id" --output "$source" &&
    python3 recover_image.py "$source" "$output"
)
```

Use the ID of a completed project in your account with one PNG. Open the final PNG. To reopen it through Semantic Kernel, run the Python command again with the same two filenames.
