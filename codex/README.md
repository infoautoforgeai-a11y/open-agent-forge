# OpenAI Codex adapter notes

This directory contains adapter notes only. The canonical content lives at the repository root (`skills/`, `agents/`) and is client-agnostic.

## What to copy

- Portable skills: copy the contents of `skills/repo-audit/` into the instructions location used by your Codex workflow — for example, fold the skill's guidance into the repository's `AGENTS.md` or an equivalent instructions file, if that matches current Codex conventions.
- Role prompts: copy the relevant `agents/*.md` file into the prompts/instructions location used by your workflow.

## Important

Codex instruction-file conventions (such as `AGENTS.md`), supported locations, and any skill/plugin mechanisms change frequently. This repository does **not** claim verified compatibility. Before installing, check OpenAI's current official Codex documentation to confirm:

- which instruction files are read and from where,
- how Markdown skills and prompts should be packaged,
- any frontmatter or schema requirements.

If you verify behavior against the official docs, record the date and doc source in `docs/compatibility.md` and update this note.
