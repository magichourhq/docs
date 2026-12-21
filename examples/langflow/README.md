# Magic Hour for Langflow

A first-party custom component that exposes Magic Hour's hosted image, video, and audio tools through Langflow's canonical `MCPToolsComponent`. It connects to `https://mcp.magichour.ai/` over Streamable HTTP. There is no second REST wrapper or hosted service to maintain. This integrates **Langflow**; it does not add Langfuse tracing.

## Use in Langflow

Already have an image project? Start with the [importable editor example](#importable-editor-example) to check its status without generating another image.

Tested with `lfx==1.12.7` (Langflow's component runtime). Recheck compatibility before using other versions.

1. In a Langflow flow, add a **Custom Component**, open its code editor, replace the scaffold with [magic_hour.py](magic_hour.py), and save.
2. Enter your [Magic Hour API key](https://magichour.ai/developer?tab=api-keys&utm_source=langflow&utm_medium=integration) in the secret input. Use a Langflow secret/global variable for shared flows; do not hard-code the value in source or exported flow JSON.
3. Enable **Tool Mode** and connect the Toolset output to an Agent's Tools input. The component discovers the hosted server's current tools and schemas at runtime.
4. Ask the Agent to generate an image using `flux-2-klein`, resolution `640px`, and `image_count=1`. Have it retain the returned project ID, then use `get_image_project` or the hosted wait helper to retrieve the completed output. Generations consume your Magic Hour credits.
5. Alternatively, select one tool in the component's Tool dropdown, refresh its schema, fill its generated inputs, and run the component directly.

Tool discovery alone is not proof that a key can generate. Creation returns an accepted project ID; completion requires retrieving that project. Never automatically repeat a generation after a lost response or a waiting timeout.

The API key is a `SecretStrInput`. Runtime authentication headers participate in Langflow's hashed tool-cache key, including before Tool Mode cache lookup, so rotating the key does not reuse tools bound to the old key. The wrapper returns a credential-free server configuration to the editor and keeps the static API-key field when switching tools. Existing Langflow execution, tool schemas, and timeout controls remain inherited.

## Runnable example

Use Python 3.10–3.14. Set `MAGIC_HOUR_API_KEY` in your environment using a key for the account that owns the project. Keep it out of the source and command history.

```sh
cd examples/langflow
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python example.py --help
```

**Keep a copy of earlier results first.** Both commands below write `magic-hour-project.json` in the current directory before checking project status. Resuming replaces that file with the supplied ID, even if the lookup fails. The default output path is `magic-hour.png`. Choose an unused filename with `--output` to keep a previous image.

### Download an existing image

Replace `YOUR_PROJECT_ID` with the image project's ID. This command waits for completion and saves the first download without another generation charge.

```sh
.venv/bin/python example.py --resume YOUR_PROJECT_ID --output recovered.png
```

### Generate one image

```sh
.venv/bin/python example.py --generate
```

This command makes **one paid request** for a square image with `flux-2-klein` at `640px`. [Check the price](https://docs.magichour.ai/integration/langflow#connect-a-langflow-agent-to-magic-hour) before running it. The example saves `projectId` and `creditsCharged` when the request is accepted.

If waiting or downloading fails, copy `projectId` from the saved file and run `--resume` with that ID. Repeating `--generate` starts another paid request. If the request was interrupted before you received an ID, check [My Library](https://magichour.ai/my-library) before trying again.

## Verification

```sh
.venv/bin/pytest -q tests
.venv/bin/ruff check magic_hour.py example.py tests
```

The automated compatibility tests instantiate the actual lfx component and check inputs, credential rotation, cache isolation, parent discovery delegation, and Tool Mode configuration. The hosted MCP server was also tested with an authenticated image generation and completion retrieval; see [validation](../../integration/creative-integrations-validation.md). The component was then verified in the full Langflow 1.12.7 editor: a global secret refreshed 46 tools, selecting image-project retrieval created its dynamic ID field, and Run component returned the completed project in the output inspector. A portable imported copy also passed the authenticated flow-run API. Upstream component-catalog acceptance remains pending.

## Importable editor example

Download [retrieve-image.flow.json](retrieve-image.flow.json) and [import it into Langflow](https://docs.magichour.ai/integration/langflow#retrieve-an-existing-image-in-langflow). It embeds the component source. You can run it without installing the Python example or an agent model.

Select the `MAGIC_HOUR_API_KEY` credential, check that **Tool** is `get_image_project` and enter your own image project ID in **Id**. Run once and inspect **Response**. [This completed lookup](publishing/editor-output.png) shows the returned ID and status. The flow retrieves a project without generating another image.
