# Contributing to open-agent-forge

Thanks for your interest in improving this portable skills and agent pack!

## Ground rules

- This project is repository-only: no websites, no SaaS, no hosted services.
- Preserve existing content. Review a file before you change it; do not overwrite unrelated material.
- Keep everything portable and client-agnostic: canonical skills live at the repo root, not inside any single client's directory.

## How to add a skill

1. Create `skills/your-skill-name/SKILL.md`.
2. Start the file with YAML frontmatter:

   ```yaml
   ---
   name: your-skill-name
   description: One or two sentences describing what the skill does and when to use it.
   ---
   ```

3. Write a body that covers: purpose, when to use, step-by-step workflow, output format, and safety rules.
4. Run the validator and tests locally:

   ```bash
   python scripts/validate_skills.py
   python -m unittest discover -s tests -v
   ```

## How to update agent role prompts

- Role prompts live in `agents/*.md` and are plain Markdown system prompts.
- Keep them client-agnostic; client-specific behavior belongs in `claude-code/`, `codex/`, or `antigravity/` notes.

## How to update client adapter notes

- Client-specific paths and support must be verified against the current official documentation of each client. Cite the docs you checked and note the date in `docs/compatibility.md`.
- Do not claim compatibility that you have not verified.

## Safety

All contributions must follow `docs/safety.md`. Skills must not instruct agents to perform destructive actions without explicit user confirmation.

## Pull requests

- Keep PRs focused; one skill or one doc area per PR is easiest to review.
- CI runs the validation tests on every push and pull request; make sure they pass.

## License

By contributing, you agree that your contributions are licensed under the MIT License (see `LICENSE`).
