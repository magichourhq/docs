---
name: magichour
description: Connect Magic Hour MCP or plugins, integrate the REST API, estimate credits, create or edit images, video and audio, or recover a project by ID.
---

# Magic Hour developer docs

## Choose a connection

- **Look up API details.** Use the [Markdown index](https://docs.magichour.ai/llms.txt) or the
  [API Docs MCP](https://docs.magichour.ai/integration/api-docs-mcp.md) at `https://docs.magichour.ai/mcp`.
  If you know the HTTP method and path template, find the exact reference with
  `query_docs_filesystem_magic_hour_api_docs`. For example, pass
  `rg -l -F -x 'REST Endpoint GET /v1/account' /api-reference` as the `command`.
  Keep placeholders such as `{id}` and read the matching page. For natural-language
  questions or an exact lookup with no match, use `search_magic_hour_api_docs` and
  [verify fields and paths](https://docs.magichour.ai/integration/api-docs-mcp.md#find-an-exact-field-or-path-with-mcp).
  Keep private data out of public queries.
- **Use an assistant.** Reuse the Magic Hour connection or
  [choose a client and sign-in method](https://docs.magichour.ai/integration/model-context-protocol.md#connect-a-client)
  for `https://mcp.magichour.ai/`. Check [which plugins connect an account](https://docs.magichour.ai/integration/agent-plugins.md)
  before adding another server. [Workflow skills](https://github.com/magichourhq/skills) guide prompting and review.
- **Use a terminal.** [Preview a request locally](https://docs.magichour.ai/get-started/cli.md#preview-a-video-without-an-api-key)
  with `mh` and `--dry-run`.
- **Build an app or automate a batch.** Follow the [API quickstart](https://docs.magichour.ai/get-started/quick-start.md)
  and [OpenAPI spec](https://docs.magichour.ai/api-reference/openapi.json). Keep `MAGIC_HOUR_API_KEY` server-side.
  Send it as a bearer token to `https://api.magichour.ai`.

## Recover an existing project

Use the account that created the project. Check for an existing job before spending credits again.

- **Have the ID?** [Retrieve the output](#retrieve-the-output). Retry a timed-out wait or download with that ID.
- **Lost the ID?** [Find it in My Library](https://docs.magichour.ai/integration/project-errors.md#find-a-project-id-in-my-library).
  If [`list_video_projects`](https://docs.magichour.ai/integration/model-context-protocol.md#find-a-video-without-an-id)
  is available, omit `status` to include unfinished videos. Confirm the name and creation time.
  Use `list_saved_items` only for saved inputs.
- **No creation response?** Check whether the original request sent an `Idempotency-Key` as an
  [MCP argument](https://docs.magichour.ai/integration/model-context-protocol.md#recover-a-timed-out-mcp-request)
  or [REST header](https://docs.magichour.ai/integration/adding-api-to-your-app.md#safe-retries-with-idempotency-keys).
  If the client sent the key less than 24 hours ago, retry only the same authorized request with the same account and key.
  If the original request never started, the retry can spend credits. Without that key or after 24 hours,
  look for the project first. If the outcome is still unknown, ask before risking a second charge.
- **Stop a render?** Guide the user to [cancel in My Library](https://docs.magichour.ai/integration/adding-api-to-your-app.md#job-cancellation).
  [Deleting a project](https://docs.magichour.ai/integration/model-context-protocol.md#before-deleting-an-mcp-project) won't stop it or return credits.
  Confirm the project ID and all affected outputs before permanent deletion.

## Create or edit media

1. Choose a [workflow](https://docs.magichour.ai/integration/commercial-media-workflows.md).
   For cuts, titles, logos or a soundtrack, [reuse finished clips](https://docs.magichour.ai/integration/mcp-tools.md#edit-a-finished-video-without-spending-credits).
   For provider comparisons, [evaluate cost and quality](https://docs.magichour.ai/integration/evaluating-media-apis.md) on the user's workload.
2. Check the balance with `get_account_info` or `GET /v1/account`. Verify
   [model access](https://docs.magichour.ai/api-reference/models.md) and [estimate credits](https://docs.magichour.ai/billing/overview.md#estimate-your-cost)
   for the requested settings. The [core MCP profile](https://docs.magichour.ai/integration/mcp-tools.md#use-a-smaller-tool-list)
   omits estimates. Use the full list or an authorized REST estimate when supported.
   Never create a project to check the price.
   For Text to Video with a [reference clip](https://docs.magichour.ai/integration/mcp-files.md#estimate-a-video-with-a-reference-clip),
   set `has_video_reference: true` on the estimate only.
3. For [MCP attachments and saved media](https://docs.magichour.ai/integration/mcp-files.md), use the
   [tool name and inputs](https://docs.magichour.ai/integration/mcp-tools.md) the client lists. For [API uploads](https://docs.magichour.ai/integration/inputs-and-outputs.md),
   send the file bytes before using the returned `file_path`. Local paths stay on the client.
4. Generate only within the user's authorization. Save a fresh UUID per generation, including separate
   keys for an image and its animation. Send it as the `Idempotency-Key` REST header or top-level MCP
   argument when listed. Save the returned project ID and `credits_charged`.
5. On HTTP 402, [check the refusal code](https://docs.magichour.ai/integration/mcp-tools.md#when-mcp-reports-insufficient-credits).
   Report the credit shortfall or plan limit. Ask before changing the user's settings or starting checkout.

## Retrieve the output

1. Poll the matching image, video or audio project by `id`, use its [MCP wait tool](https://docs.magichour.ai/integration/model-context-protocol.md#reopen-an-existing-mcp-project)
   or [download by ID with the CLI](https://docs.magichour.ai/get-started/cli.md#download-a-project-by-id).
   On core, pass `id` to `wait_for_image_project`, `wait_for_video_project` or `wait_for_audio_project`
   and read `exact_download_urls` on completion.
   For webhooks, [verify the raw-body signature](https://docs.magichour.ai/integration/webhook/secure-handler.md).
2. On `complete`, use the full signed URL even if there's [no inline preview](https://docs.magichour.ai/integration/model-context-protocol.md#why-did-mcp-return-a-link-instead-of-a-preview).
   Keep it private. For an expired link, read the same project again. MCP download helpers take `project_id`.
   Verify the file before reporting a successful download.
3. On `error` or `canceled`, stop polling and report the status and project ID.
   For a completed project with no files, [check availability](https://docs.magichour.ai/integration/inputs-and-outputs.md#getting-fresh-download-urls).
