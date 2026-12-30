# Compatibility notes

This repository is a **repository-only portable skills and agent pack**. The canonical content (skills, agent prompts) is plain Markdown with a small YAML frontmatter block, which is intentionally simple and portable.

## What is portable by design

- `skills/*/SKILL.md` files are Markdown with YAML frontmatter (`name`, `description`). Any client that can read files can consume them, once copied to the location that client expects.
- `agents/*.md` files are plain-text system/role prompts with no client-specific syntax.
- `scripts/validate_skills.py` is plain Python 3 with no third-party dependencies.

## Client-specific paths must be verified

Installation locations, frontmatter fields, and packaging formats differ between clients and **change over time**. This repository does not claim verified compatibility with any specific client version. Before installing, check:

| Client | Adapter notes | Verify against |
| --- | --- | --- |
| Claude Code | `claude-code/README.md` | Anthropic's current official Claude Code documentation |
| OpenAI Codex | `codex/README.md` | OpenAI's current official Codex documentation |
| Google Antigravity | `antigravity/README.md` | Google's current official Antigravity documentation |

## Support matrix (unverified by default)

| Feature | Claude Code | OpenAI Codex | Google Antigravity |
| --- | --- | --- | --- |
| Reads copied Markdown skills | Verify | Verify | Verify |
| YAML frontmatter in skill files | Verify | Verify | Verify |
| Agent role/system prompt files | Verify | Verify | Verify |

"Verify" means: check the client's current official docs and update this table (with the date you checked) in a pull request. Do not mark anything supported until it has been confirmed against official documentation.

## Adding verified compatibility info

When you verify a client's behavior:

1. Update the relevant row in the table above with a date and a link to the official docs you consulted.
2. Update the matching adapter note (`claude-code/`, `codex/`, or `antigravity/`) if the install path changed.
3. Keep the claim narrow: state exactly what was verified, on which date, using which official source.
