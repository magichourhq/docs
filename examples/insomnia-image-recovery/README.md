# Recover a Magic Hour image with Insomnia

Use the [Insomnia collection](magic-hour-image-recovery.insomnia.yaml) to verify your account, open a completed image project, and save its PNG. These are read-only requests and use no generation credits.

Import the YAML into an Insomnia Local Vault project. Store your existing Magic Hour API key as a Secret in a private global sub-environment. Select that secret in the Bearer Token field of the first two requests. Set `image_project_id` and `media_path_and_query` in a private collection sub-environment.

1. Send **Get the current Magic Hour account** and check that it returns the intended account.
2. Set `image_project_id` to your completed image project ID. Send **Get an existing image project** and check that the returned ID matches, the status is `complete`, and there is one PNG download.
3. Copy the part of the download URL after `https://videos.magichour.ai/` into `media_path_and_query`. Preserve the query string and keep it private. Send **Download the completed image**, then save the response body as a PNG. The download request uses the signed URL with no bearer header.

To recover the same image later, use the same project ID and repeat the last two steps to get a fresh download URL. Keep the collection’s private values and response history local.
