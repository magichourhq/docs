# Magic Hour n8n workflows

- **n8n Cloud:** An instance owner or admin can select **+** in the editor, search for [Magic Hour](https://n8n.io/integrations/magic-hour/) and install the verified node. Everyone on the instance can then use it.
- **Self-hosted n8n:** In [**Settings → Community Nodes → Install**](https://docs.n8n.io/integrations/community-nodes/installation-and-management/), enter `@magichourhq/n8n-nodes-magichour`. If you use the older unscoped package, follow the [migration instructions](https://github.com/magichourhq/n8n-nodes-magichour#installation).

## Workflows for the official node

1. Download a workflow below. For JSON files in this folder, open the file on GitHub and select **Download raw file**.
2. In the n8n workflow menu, choose [**Import JSON**](https://docs.n8n.io/build/manage-workflows/export-and-import). In n8n 2.44.6, choose **Import → From file**.
3. Save your [API key](https://magichour.ai/developer?tab=api-keys) in a **Magic Hour API** credential and select it on the Magic Hour node. Keep the key out of the JSON.

### Retrieve an existing result

- [Recover a generation](recover-generation.json) with **Project → Get Status**. Enter the original project ID. Leave **Project Type** on **Video** for a clip or choose **Image** for a still. When the status is `complete` and a download is available, open **Download result → Binary → data**. If the project is queued or rendering, run this workflow again later with the same ID.
- [Check an image project with an AI agent](https://raw.githubusercontent.com/magichourhq/n8n-nodes-magichour/0.3.4/workflows/recover-project-with-ai.example.json). Connect Ollama and replace `YOUR_EXISTING_IMAGE_PROJECT_ID`. The agent reports the project ID, status and credits charged. The model receives the project response, which can include temporary download links.

Neither workflow creates another Magic Hour project. If a generation times out, copy its project ID from the original execution or error before retrying anything. Running the creation step again can charge you twice.

### Create a new image or video

These workflows spend credits. Check [pricing](https://docs.magichour.ai/billing/overview) and your plan before running them. Auto Reload can charge your card. Leave automatic retries off on creation steps.

| Workflow                                                                                                                                                  | Before running                                                                                                 | Where to find the file              |
| --------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ----------------------------------- |
| [Generate a product image](generate-product-image.json)                                                                                                   | Edit the sample prompt for one square 640px image with Flux 2 Klein.                                           | **Download result → Binary → data** |
| [Animate a product photo for one second](animate-product-image.json)                                                                                      | Set **Image URL** to a direct image link for LTX 2.5 at 480p.                                                  | **Download result → Binary → data** |
| [Animate a product photo for five seconds](https://raw.githubusercontent.com/magichourhq/n8n-nodes-magichour/0.3.4/workflows/image-to-video.example.json) | Review or replace the image in **Fetch Sample Image**. Running it with the sample also spends credits at 720p. | **Download Video → Binary → data**  |

The two creation workflows in this folder wait for `succeeded` and use `outputUrl`. **Get Status** returns the API response instead. It uses `complete` and `downloads[0].url`. Keep the full signed URL and leave authentication off on the download request.

To save the result elsewhere, connect the download step to Google Drive or S3 using the binary field `data`. For a private Drive input, download the file with its authenticated connector. Set **Image Source** to **From Previous Node** and **Image Field Name** to the connector's binary field.

To start from Sheets, Airtable, Shopify or a CRM, replace the manual trigger and map the source fields into the Magic Hour node. Check how many items the trigger sends. Each input can start a separate paid generation.

The three files in this folder were checked by importing and exporting their workflow steps in self-hosted n8n 2.44.6 with Magic Hour 0.3.4. The check ran offline and did not create or retrieve media.

## Workflows for the legacy node

For existing self-hosted installations of `@gladiator1st/n8n-nodes-magichour`, the [earlier workflow files](https://github.com/magichourhq/docs/tree/bd56f4fa8e17fd15091aad06629b4c14d56495b1/examples/n8n) remain available.
