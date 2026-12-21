---
name: magichour
description: Connect Magic Hour MCP or plugins, integrate the REST API, estimate credits, create or edit images, video and audio, or recover a project by ID.
---

# Magic Hour developer docs

## Choose a connection

- **Look up API details.** Use the [Markdown index](https://docs.magichour.ai/llms.txt) or the
  [API Docs MCP](https://docs.magichour.ai/integration/api-docs-mcp.md) at `https://docs.magichour.ai/mcp`.
  Search with `search_magic_hour_api_docs` and [verify fields and paths](https://docs.magichour.ai/integration/api-docs-mcp.md#find-an-exact-field-or-path-with-mcp).
  Keep private data out of public queries.
- **Use an assistant.** Reuse an existing Magic Hour connection. Otherwise
  [choose a client and sign-in method](https://docs.magichour.ai/integration/model-context-protocol.md#connect-a-client)
  for `https://mcp.magichour.ai/`. Check [which plugins connect an account](https://docs.magichour.ai/integration/agent-plugins.md)
  before adding another server. [Workflow skills](https://github.com/magichourhq/skills) guide prompting and review.
- **Use a terminal.** [Preview a request locally](https://docs.magichour.ai/get-started/cli.md#preview-a-video-without-an-api-key)
  with `mh` and `--dry-run`.
- **Build an app or automate a batch.** Follow the [API quickstart](https://docs.magichour.ai/get-started/quick-start.md)
  and [OpenAPI spec](https://docs.magichour.ai/api-reference/openapi.json). Keep `MAGIC_HOUR_API_KEY` server-side.
  Send it as a bearer token to `https://api.magichour.ai`.

## Recover an existing project

Start here for a timeout, interrupted chat or expired link. Use the account that created the project.

- **Have the ID?** [Retrieve the output](#retrieve-the-output). A wait or download timeout doesn't require a new generation.
- **Lost the ID?** [Find the image or audio in My Library](https://docs.magichour.ai/integration/project-errors.md#find-a-project-id-in-my-library).
  For video, call [`list_video_projects`](https://docs.magichour.ai/integration/model-context-protocol.md#find-a-video-without-an-id)
  without a status filter so unfinished jobs appear. Confirm the project before using its ID.
- **No creation response?** Check whether the original request sent an `Idempotency-Key` as an
  [MCP argument](https://docs.magichour.ai/integration/model-context-protocol.md#recover-a-timed-out-mcp-request)
  or [REST header](https://docs.magichour.ai/integration/adding-api-to-your-app.md#safe-retries-with-idempotency-keys).
  If the client sent the key less than 24 hours ago, retry only the same authorized request with the same account and key.
  If the original request never started, the retry can spend credits. Without that key or after 24 hours,
  look for the project first. If the outcome is still unknown, ask before risking a second charge.

## Create or edit media

1. Choose a [workflow](https://docs.magichour.ai/integration/commercial-media-workflows.md) for the requested result.
   For cuts, titles, logos or a soundtrack, [reuse finished clips](https://docs.magichour.ai/integration/mcp-tools.md#edit-a-finished-video-without-spending-credits).
   To compare costs and quality on the user's workload, use the [API evaluation guide](https://docs.magichour.ai/integration/evaluating-media-apis.md).
2. Check access and balance with `get_account_info` or `GET /v1/account`. Verify
   [model access](https://docs.magichour.ai/api-reference/models.md) and [get a read-only estimate](https://docs.magichour.ai/billing/overview.md#estimate-your-cost)
   for the intended settings. Generation uses credits. Create media only within the user's authorization.
3. For [MCP attachments and saved media](https://docs.magichour.ai/integration/mcp-files.md), use the
   [tool name and inputs](https://docs.magichour.ai/integration/mcp-tools.md) the client lists. For [API uploads](https://docs.magichour.ai/integration/inputs-and-outputs.md),
   send the file bytes before using the returned `file_path`. Local paths stay on the client.
4. Before submitting, save a fresh UUID for each intended generation. Send it as the
   `Idempotency-Key` REST header or top-level MCP argument when listed. Use separate keys
   for an image and the video made from it. Save the returned project ID.

## Retrieve the output

1. Poll the matching image, video or audio project by `id`, use its [MCP wait tool](https://docs.magichour.ai/integration/model-context-protocol.md#reopen-an-existing-mcp-project)
   or [download by ID with the CLI](https://docs.magichour.ai/get-started/cli.md#download-a-project-by-id).
   For webhooks, [verify the raw-body signature](https://docs.magichour.ai/integration/webhook/secure-handler.md).
2. On `complete`, download the file using the full signed URL. If it expires, read the same project for a fresh link.
   MCP download helpers take `project_id`. For `error` or `canceled`, report the status and project ID.
