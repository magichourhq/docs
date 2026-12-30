# Recover a Magic Hour image in Rivet

Retrieve a completed Magic Hour image and pass it through an editable Rivet graph.

Install the [Magic Hour CLI](https://github.com/magichourhq/magic-hour-cli/releases) and sign in with `mh login`. Use Node.js 24.

In a new folder with both example files, run:

```sh
npm install @ironclad/rivet-core@1.25.0 @ironclad/rivet-node@1.25.0
project_id=COMPLETED_IMAGE_PROJECT_ID
source="magic-hour-${project_id}.source.png"
output="magic-hour-${project_id}.png"
(umask 077 && mh image download "$project_id" --output "$source") &&
  node recover-image.mjs "$source" "$output"
```

Use the ID of a completed project in your account with one PNG. Open the final PNG. Run the Node.js command again with the same filenames to reopen the saved graph and PNG.
