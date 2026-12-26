# Magic Hour API Documentation

Read the [Magic Hour API docs](https://docs.magichour.ai) online or give your coding agent
the [Markdown index](https://docs.magichour.ai/llms.txt).

## Try a request

- **Without an API key or credits**, [save a sample image in Python or Node.js](https://docs.magichour.ai/integration/development-and-testing#mock-server-recommended-for-development)
  or [preview a video request in the CLI](https://docs.magichour.ai/get-started/cli#preview-a-video-without-an-api-key).
- **To generate media**, follow the [API quickstart](https://docs.magichour.ai/get-started/quick-start).
  Choose the image or Face Swap video example and save the project ID.
- **Already have an ID?** [Check the project](https://docs.magichour.ai/integration/project-errors#look-up-a-project)
  or [download the result with the CLI](https://docs.magichour.ai/get-started/cli#download-a-project-by-id).
  Submitting the same prompt again can spend credits twice.

## Connect a coding agent

| Goal | MCP server | Access |
| --- | --- | --- |
| [Search API docs and examples](https://docs.magichour.ai/integration/api-docs-mcp) | `https://docs.magichour.ai/mcp` | No account or API key |
| [Create media or retrieve a project](https://docs.magichour.ai/integration/model-context-protocol#connect-a-client) | `https://mcp.magichour.ai/` | Sign in or use an API key. Generation uses credits. |

Give your agent the [docs skill](https://docs.magichour.ai/skill.md) to help it choose a tool,
check costs and recover a job. For media workflows, [choose a plugin](https://docs.magichour.ai/integration/agent-plugins)
or use [Magic Hour agent skills](https://github.com/magichourhq/skills) with an existing MCP or API connection.

## Local Development

Use Node.js 22 for local development; the current Mintlify preview fails under Node.js 26.

Next run

```
yarn install
```

then

```
yarn dev
```

and visit http://localhost:3001.
