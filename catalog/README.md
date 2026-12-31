# GitHub-only tool catalog

The catalog is discovered **only from public GitHub repositories** using GitHub's official repository search API. It does not import entries from third-party lists, directories, package registries, blogs, or vendor websites.

## What is included

- `github-search-queries.txt`: broad, editable discovery queries across AI agents, MCP, developer tools, security, testing, infrastructure, databases, observability, and more.
- `github-tools.json`: generated repository index with source URL, description, language, topics, stars, activity dates, archive state, and GitHub's license metadata.
- `../scripts/sync_github_tools.py`: standard-library-only discovery and deduplication script.
- `../.github/workflows/sync-github-catalog.yml`: weekly refresh and manual refresh workflow.

## Run locally

Set a GitHub token with public repository search access, then run:

```bash
GITHUB_TOKEN=YOUR_TOKEN python scripts/sync_github_tools.py
```

Optional: set `GITHUB_SEARCH_PAGES` (1–10; default 10). GitHub limits repository search to 1,000 results per query. Add more focused queries to improve coverage.

## Accuracy and licensing

A repository appearing in the index means GitHub search discovered it; it does **not** mean the project was tested, endorsed, secure, maintained, or integrated into Claude Code, Codex, or Antigravity. `license_spdx` is GitHub-provided metadata; `NOASSERTION` means GitHub did not provide a recognized SPDX identifier. Check the repository's actual LICENSE file before reuse.

The index intentionally includes repository metadata, not copied upstream source code. This avoids silently importing third-party code with incompatible licenses. Archived repositories are retained but marked. Forks, private repositories, and disabled repositories are excluded.

## Coverage

No finite search can guarantee every tool on GitHub: GitHub search has per-query result limits and depends on query matching and repository metadata. The workflow continuously expands and refreshes the index. Add a query by editing `github-search-queries.txt` and committing it.
