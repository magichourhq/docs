# Recover a Magic Hour image in Processing

This sketch places a completed Magic Hour PNG in a 768 × 768 review image. Use a completed project with one 640 × 640 PNG. The example was verified on Linux ARM64 with stock [Processing 4.5.7](https://github.com/processing/processing4/releases).

From this folder, set the project ID and point to your Magic Hour API key file. Keep the key file outside the repository and owned by your user with mode \`0600\`.

\`\`\`sh
export MAGIC_HOUR_IMAGE_PROJECT_ID='<completed-image-project-id>'
export MAGIC_HOUR_API_KEY_FILE='/path/to/private/key-file'
python3 ../bentoml/recover_magic_hour.py
mkdir -p MagicHourReview/data
cp output/magic-hour-image.png MagicHourReview/data/saved-magic-hour.png
\`\`\`

Run the sketch with your Processing launcher.

\`\`\`sh
/path/to/Processing cli --sketch="$PWD/MagicHourReview" --output="$PWD/build" --run
\`\`\`

Open \`MagicHourReview/magic-hour-review.png\` to view the result. You can run the saved sketch again with the PNG in its data folder.
