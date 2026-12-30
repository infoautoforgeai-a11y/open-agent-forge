# Claude Code adapter notes

This directory contains adapter notes only. The canonical content lives at the repository root (`skills/`, `agents/`) and is client-agnostic.

## What to copy

- Portable skills: copy `skills/repo-audit/` (and any future `skills/*` directory) into the skills location used by your Claude Code installation.
- Role prompts: copy the relevant `agents/*.md` file into the instructions/prompts location used by your workflow.

## Important

Claude Code's configuration directory locations, supported frontmatter fields, and skill packaging conventions change frequently. This repository does **not** claim verified compatibility. Before installing, check Anthropic's current official Claude Code documentation to confirm:

- where skills and custom commands should be placed,
- which YAML frontmatter fields are supported in skill files,
- how role/system prompts should be provided.

If you verify behavior against the official docs, record the date and doc source in `docs/compatibility.md` and update this note.
