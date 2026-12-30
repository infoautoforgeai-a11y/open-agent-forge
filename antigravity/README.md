# Google Antigravity adapter notes

This directory contains adapter notes only. The canonical content lives at the repository root (`skills/`, `agents/`) and is client-agnostic.

## What to copy

- Portable skills: copy `skills/repo-audit/` (and any future `skills/*` directory) into the skills/agent instructions location used by your Antigravity setup.
- Role prompts: copy the relevant `agents/*.md` file into the prompts location used by your workflow.

## Important

Antigravity's agent/skill configuration format, paths, and support are evolving, and this repository does **not** claim verified compatibility. Before installing, check Google's current official Antigravity documentation to confirm:

- where skills and agent instructions should be placed,
- which file formats and frontmatter are supported,
- how role prompts should be provided.

If you verify behavior against the official docs, record the date and doc source in `docs/compatibility.md` and update this note.
