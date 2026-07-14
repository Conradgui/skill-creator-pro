<!-- Modified from OpenAI's Skill Creator in 2026; see the repository NOTICE. -->

# `agents/openai.yaml` Fields

`agents/openai.yaml` is product metadata for the Codex harness. Keep runtime instructions in
`SKILL.md`; keep UI presentation, tool dependencies, and invocation policy here.

## Full example

```yaml
interface:
  display_name: "Human-facing skill name"
  short_description: "Human-facing description, 25 to 64 characters"
  icon_small: "./assets/small-400px.png"
  icon_large: "./assets/large-logo.svg"
  brand_color: "#3B82F6"
  default_prompt: "Use $skill-name to complete a representative task."

dependencies:
  tools:
    - type: "mcp"
      value: "github"
      description: "GitHub MCP server"
      transport: "streamable_http"
      url: "https://api.githubcopilot.com/mcp/"

policy:
  allow_implicit_invocation: false
```

## Rules

- Quote every string value and leave keys unquoted.
- Generate `display_name`, `short_description`, and `default_prompt` from the finished skill rather
  than from its working title.
- Keep `short_description` between 25 and 64 characters.
- Write `default_prompt` as one short representative request that explicitly mentions `$skill-name`.
- Include icons or `brand_color` only when the user or an existing design system supplies them.
- Include a `dependencies.tools` item only for a real runtime dependency.
- Set `policy.allow_implicit_invocation: false` for an explicit-only skill. Omit the policy block to
  use implicit invocation by default.

## Field meanings

- `interface.display_name`: title shown in skill lists and chips.
- `interface.short_description`: compact UI explanation for scanning.
- `interface.icon_small`: small icon path relative to the skill folder.
- `interface.icon_large`: large icon or logo path relative to the skill folder.
- `interface.brand_color`: hexadecimal UI accent color.
- `interface.default_prompt`: example prompt inserted when invoking the skill.
- `dependencies.tools[].type`: dependency category; currently `mcp`.
- `dependencies.tools[].value`: dependency identifier.
- `dependencies.tools[].description`: human-readable purpose.
- `dependencies.tools[].transport`: MCP connection type.
- `dependencies.tools[].url`: MCP endpoint.
- `policy.allow_implicit_invocation`: whether Codex may load the skill without explicit user naming.
