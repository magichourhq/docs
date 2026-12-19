# Magic Hour n8n workflows

- **n8n Cloud:** An instance owner or admin can select **+** in the editor, search for [Magic Hour](https://n8n.io/integrations/magic-hour/) and install the verified node. Everyone on the instance can then use it.
- **Self-hosted n8n:** In **Settings → Community Nodes → Install**, enter [`@magichourhq/n8n-nodes-magichour`](https://www.npmjs.com/package/@magichourhq/n8n-nodes-magichour). If you use the older unscoped package, follow the [migration instructions](https://github.com/magichourhq/n8n-nodes-magichour#installation).

## Workflows for the official node

Import a workflow from version `0.3.4`. Save your [API key](https://magichour.ai/developer?tab=api-keys) in a **Magic Hour API** credential and select it on the Magic Hour node. Keep the key out of the JSON.

- [Check an existing image project with an AI agent](https://raw.githubusercontent.com/magichourhq/n8n-nodes-magichour/0.3.4/workflows/recover-project-with-ai.example.json). Connect Ollama and replace `YOUR_EXISTING_IMAGE_PROJECT_ID`. The agent reports the project ID, status and credits charged without creating a new image.
- [Animate a product photo](https://raw.githubusercontent.com/magichourhq/n8n-nodes-magichour/0.3.4/workflows/image-to-video.example.json). This example spends credits on a five-second video at 720p. Check [pricing](https://docs.magichour.ai/billing/overview) before running it. Open **Download Video → Binary → data** to save the MP4.

If the video times out, keep the project ID from the error. Choose **Project → Get Status → Video** and enter that ID. When the status is `complete`, use the full `downloads[0].url` in an HTTP Request node with **Response Format → File**. Running the creation step again can charge you twice.

## Workflows for the legacy node

The workflow JSON files below reference the earlier [`@gladiator1st/n8n-nodes-magichour`](https://www.npmjs.com/package/@gladiator1st/n8n-nodes-magichour) package. To import these files as written, install that package on self-hosted n8n and select your own Magic Hour credential after import.

| Workflow                                                | Setup                                                                                                                    | Output                                                          |
| ------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------- |
| [Generate a product image](generate-product-image.json) | Replace the product prompt; uses Flux 2 Klein, one 640px image                                                           | Binary PNG in `data`                                            |
| [Animate a product photo](animate-product-image.json)   | Set a direct image URL or uploaded `file_path`; one-second LTX 2.3 at 480p, supported by the current node's model picker | Binary video in `data`                                          |
| [Recover a generation](recover-generation.json)         | Set an existing video project ID; switch resource/operation and fill Image Project ID for an image                       | Completed file in `data`, without submitting another generation |

Download the result from the n8n execution, or connect **Download result** to a Google Drive Upload/S3/storage node with binary input field `data`. To drive generation from Sheets, Airtable, Shopify or a CRM, replace the manual trigger and map its fields into the Magic Hour node. Source/destination accounts and permissions must be configured in your own instance.

Each flow explicitly checks `status === complete` before downloading. This protects the examples if the earlier node returns before the job completes. If execution stops, keep the project ID and use the recovery flow. Do not enable automatic retries on a paid generation step or restart the full workflow just to retrieve an existing result.

Private Drive share pages are not direct media URLs. Download the file using its authenticated source connector, obtain a Magic Hour [upload URL](https://docs.magichour.ai/api-reference/files/generate-asset-upload-urls), PUT the raw bytes without a Magic Hour bearer header, then use `file_path` as the input. Model availability, duration and cost vary by plan; verify the [API reference](https://docs.magichour.ai/api-reference) before a batch run.

Separately, real API tests produced a product image, an edited image and a playable one-second video. Those live tests exercised the Pipedream components and compiled n8n node code; they did not exercise Google/Shopify/Airtable OAuth connections. Neither these JSON files nor the recipes are claimed as approved n8n template-gallery listings.
