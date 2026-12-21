---
name: magichour
description: Choose a Magic Hour image, video, or audio workflow, connect a media creation agent, or integrate the REST API.
---

# Magic Hour developer docs

Magic Hour can generate or edit images and video, and generate speech or music. Use it for tasks
like animating a product photo, lip-syncing footage to a voiceover, or creating an image from text.
Check the [workflow guide](https://docs.magichour.ai/integration/commercial-media-workflows.md) for
required inputs and output checks. Use the [API evaluation guide](https://docs.magichour.ai/integration/evaluating-media-apis.md)
to compare cost and quality on the user's workload.

## Choose a connection

- **Create inside an assistant:** Reuse a connected Magic Hour tool or [connect Magic Hour](https://magichour.ai/mcp)
  at `https://mcp.magichour.ai/`. Check [which plugins connect an account](https://docs.magichour.ai/integration/agent-plugins.md)
  before installing another server. The [workflow skills](https://github.com/magichourhq/skills) cover
  prompting, input handling and output review. Match [creation tools to credit estimates](https://docs.magichour.ai/integration/mcp-tools.md)
  and use the exact tool name and inputs the client lists.
- **Use a terminal:** [Preview a request locally](https://docs.magichour.ai/get-started/cli.md#preview-a-video-without-an-api-key)
  with `mh` and `--dry-run`. For a saved project ID, [download the existing job](https://docs.magichour.ai/get-started/cli.md#download-a-project-by-id).
- **Build an app or automate a batch:** Follow the [API quickstart](https://docs.magichour.ai/get-started/quick-start.md).
  Read the [OpenAPI spec](https://docs.magichour.ai/api-reference/openapi.json) for exact request and response fields.
  Keep `MAGIC_HOUR_API_KEY` server-side and send it as a bearer token to `https://api.magichour.ai`.
- **Look up docs:** Use the [Markdown index](https://docs.magichour.ai/llms.txt) or the [API Docs MCP](https://docs.magichour.ai/integration/api-docs-mcp.md)
  at `https://docs.magichour.ai/mcp`. Search with `search_magic_hour_api_docs` and
  [verify the exact field or path](https://docs.magichour.ai/integration/api-docs-mcp.md#find-an-exact-field-or-path-with-mcp).
  Keep private data out of public queries.

## Get to a finished file

1. Check authorization and balance via the MCP account tool or `GET /v1/account`. Check
   [model access and credit costs](https://docs.magichour.ai/api-reference/models.md) for the selected
   inputs and settings. Use the [read-only credit estimates](https://docs.magichour.ai/billing/overview.md#estimate-your-cost)
   to price supported settings before submitting. Generation uses credits. Create media only within
   the user's authorization.
2. Follow the [input and output guide](https://docs.magichour.ai/integration/inputs-and-outputs.md)
   for assets. A local path is not a Magic Hour asset. Upload through the supported client path and
   pass the returned `file_path` when the tool asks for it.
3. For a REST project creation, save a unique [`Idempotency-Key`](https://docs.magichour.ai/integration/adding-api-to-your-app.md#safe-retries-with-idempotency-keys)
   with the request before sending it. If the response is lost, retry only the identical request
   with the same account and key within 24 hours. If there was no key, the window has passed or
   an MCP creation was interrupted, check [My Library](https://magichour.ai/my-library).
   For a missing video ID, use [`list_video_projects`](https://docs.magichour.ai/integration/model-context-protocol.md#find-a-video-without-an-id)
   without a status filter so unfinished jobs appear. If the outcome is still unknown, stop and ask
   before risking a second charge.
4. Once you have the project ID, save it and poll the matching image, video or audio project,
   or use its [MCP wait tool](https://docs.magichour.ai/integration/model-context-protocol.md#reopen-an-existing-mcp-project).
   After a timeout, resume with the same `id`. Use `project_id` for the MCP download helper.
   For webhook integrations, [verify the raw-body signature](https://docs.magichour.ai/integration/webhook/secure-handler.md).
5. When the project is `complete`, download the finished file using the full signed URL as returned.
   If the URL expires, retrieve the same project's download URL again. Report `error` or `canceled`
   as a failed or canceled job and return the project ID for follow-up.
