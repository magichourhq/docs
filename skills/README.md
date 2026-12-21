# Magic Hour agent skills

For API integration, give your agent the [Magic Hour docs skill](https://docs.magichour.ai/skill.md) or [install it in your project](https://docs.magichour.ai/integration/api-docs-mcp#magic-hour-docs-skill-for-coding-agents). It explains how to choose a connection, estimate credits and recover a project.

For media creation, choose a workflow from the [Magic Hour skills cookbook](https://github.com/magichourhq/skills). The MCP or API supplies the tools. Each skill helps an agent plan the work and check the output.

## Install

For Cursor, Claude Code, Codex CLI, Gemini CLI or Antigravity, [choose the plugin for your assistant](https://docs.magichour.ai/integration/agent-plugins). Check which tools it connects before adding another server.

List the available workflows with the [Skills CLI](https://skills.sh/docs/cli).

```sh
npx skills add magichourhq/skills --list
```

For example, to animate a photo, install just the Image to Video skill. Choose the client and project scope in the installer.

```sh
npx skills add magichourhq/skills --skill magic-hour-image-to-video
```

For [another workflow](https://github.com/magichourhq/skills#choose-your-workflow), replace the skill name. To install the full cookbook, use `--skill '*'`. The MIT license covers the skills. Magic Hour's service terms and credit pricing apply to hosted generation.

Connect the [Magic Hour MCP](https://magichour.ai/mcp) or provide `MAGIC_HOUR_API_KEY` securely to your runtime. Installing the skill does not create an account, provide credits, or configure credentials.

See the cookbook's [validation evidence](https://github.com/magichourhq/skills/blob/main/docs/evidence.md) for the output-quality comparisons behind the focused skills.
