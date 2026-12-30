# open-agent-forge
Free, open-source agent and skill builder with portable formats, validation, templates, and local-first execution.

## What this repository is

open-agent-forge is a **repository-only portable skills and agent pack**. It is not a website, a SaaS product, or a hosted service — it is a collection of plain-text Markdown skills, agent role prompts, and validation tooling that you copy into whichever agentic coding client you use.

The goal is one canonical set of skills and prompts that can be reused across multiple AI coding clients, including:

- **Claude Code** (Anthropic)
- **OpenAI Codex**
- **Google Antigravity**

Client-specific notes live in `claude-code/`, `codex/`, and `antigravity/`. **Important:** client-specific installation paths, frontmatter support, and feature support change frequently. This repository does not claim verified compatibility — always confirm paths and support against each client's current official documentation before relying on them (see `docs/compatibility.md`).

## Repository layout

| Path | Purpose |
| --- | --- |
| `skills/` | Portable skills. Each skill is `skills/your-skill-name/SKILL.md` with YAML frontmatter (`name`, `description`) and a Markdown body. |
| `agents/` | Agent role prompt files (plain Markdown system prompts). |
| `claude-code/` | Adapter notes for Claude Code. |
| `codex/` | Adapter notes for OpenAI Codex. |
| `antigravity/` | Adapter notes for Google Antigravity. |
| `docs/` | Compatibility and safety documentation. |
| `scripts/` | Validation tooling (`validate_skills.py`). |
| `tests/` | unittest suite for the validator. |
| `.github/workflows/` | CI that runs validation tests on pushes and pull requests. |

## Installation (copy-based)

There is no installer and no service. To use a skill:

1. Clone this repository:
   ```bash
   git clone https://github.com/infoautoforgeai-a11y/open-agent-forge.git
   cd open-agent-forge
   ```
2. Copy the skill directory you need (e.g. `skills/repo-audit/`) into the skills location your client uses. Check `claude-code/README.md`, `codex/README.md`, or `antigravity/README.md` for the copy instructions, and verify the target path against that client's current official docs.
3. Validate the pack locally:
   ```bash
   python -m unittest discover -s tests -v
   ```

## Conventions

- Skills live at `skills/*/SKILL.md` and must start with YAML frontmatter containing at least `name` and `description`.
- Skills are written client-agnostically: no client-specific paths, tools, or APIs inside `skills/` or `agents/`.
- `docs/safety.md` defines the safety rules every skill must follow.

## Validation

Run the validator directly or via the test suite:

```bash
python scripts/validate_skills.py
python -m unittest discover -s tests -v
```

CI (`.github/workflows/validate.yml`) runs the tests on every push and pull request.

## Contributing

See `CONTRIBUTING.md`.

## License

MIT — see `LICENSE`.
