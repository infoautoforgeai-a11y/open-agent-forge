# Open-source ecosystem registry

This registry is a **curated discovery index**, not a claim to contain every open-source project. The ecosystem changes constantly and no finite repository can enumerate every tool. Contributions are welcome; entries should be added by category and checked before release.

## Scope and design

Open Agent Forge stays focused on portable skills and agent instructions for Claude Code, OpenAI Codex, and Google Antigravity. It does not bundle, fork, mirror, or automatically install the tools listed here. Each integration is optional.

The registry is designed to be:
- **Open-standard-first:** Git, Markdown, YAML, JSON, shell, Python, HTTP, and MCP where useful.
- **Local-first:** tools should work locally where practical; hosted services are optional.
- **Provider-neutral:** no mandatory model vendor, paid API, cloud account, or single coding agent.
- **Composable:** skills describe how to use tools; adapters translate the same skill into each supported client.
- **Auditable:** every entry needs an official source, category, license evidence, maintenance check date, and integration status.

## Ecosystem map

The following projects are examples to guide skill coverage. They are not endorsements, bundled dependencies, or a guarantee that each project's current license or compatibility has been verified. Check the upstream repository's LICENSE and documentation before use.

| Area | Example open-source projects | Skill opportunities |
|---|---|---|
| Version control and collaboration | Git, Forgejo, Gitea | branching, commits, issues, reviews, release workflows |
| Editors and developer environments | VSCodium, Neovim, Zed | workspace setup, editor automation, project navigation |
| Languages and runtimes | Python, Node.js, Deno, Bun, Rust, Go | environment setup, dependency management, build and debug |
| Testing and quality | pytest, unittest, Playwright, Selenium, Vitest, Jest | test planning, flaky-test repair, browser testing, coverage |
| Build and task automation | CMake, Make, just, Task | reproducible builds, task runners, build diagnostics |
| Containers and orchestration | Podman, Docker Engine, Kubernetes, k3d | container workflows, manifests, local clusters |
| CI/CD | Woodpecker CI, Jenkins, GitHub Actions workflows | pipeline design, failure triage, release automation |
| API and integration | curl, HTTPie, Postman alternatives, MCP SDKs | API exploration, contract tests, MCP server creation |
| Browser automation | Playwright, Selenium, WebDriver | safe browser tasks, test automation, scraping policy |
| Security | Semgrep, Trivy, Gitleaks, OWASP ZAP, Bandit | threat modeling, secret scanning, dependency and code audits |
| Observability | OpenTelemetry, Prometheus, Grafana, Jaeger | metrics, traces, logs, incident investigation |
| Databases and data | PostgreSQL, SQLite, DuckDB, Redis, Apache Kafka | schema design, migrations, query tuning, pipelines |
| AI and model tooling | Ollama, llama.cpp, vLLM, LiteLLM, Hugging Face Transformers | local inference, model routing, evaluation, RAG |
| Agent and workflow frameworks | LangGraph, AutoGen, CrewAI, Haystack | delegation, tool use, orchestration, evaluation |
| Documentation | MkDocs, Sphinx, Docusaurus, Vale | docs generation, link checking, style and API docs |
| Packaging and supply chain | uv, pip, Poetry, npm, pnpm, Syft, Cosign | lockfiles, SBOMs, provenance, reproducible releases |

## Registry contribution rules

1. Add a tool only when it has a public upstream source and a clear use case.
2. Link to the canonical upstream project, not an unofficial download mirror.
3. Verify the license from the upstream repository's license file or SPDX metadata. Do not infer a license from a README badge.
4. Record whether the project is actively maintained and when it was last checked.
5. Mark client integration as `planned`, `experimental`, or `verified`; never claim native support based only on a project name.
6. Keep tools optional. A skill must still explain a useful workflow when a tool is unavailable.
7. Do not copy upstream code, prompts, datasets, or documentation into this repository unless the license permits it and attribution is preserved.
8. Do not store API keys, access tokens, cookies, or personal data in registry entries or example configuration.
9. Prefer small adapters and documented protocols over hard dependencies on large agent frameworks.
10. Remove or mark archived projects when upstream maintenance or security status changes.

## Suggested registry record

Each future machine-readable entry should include:

- `id`: stable lowercase identifier
- `name`: upstream project name
- `category`: one ecosystem category
- `upstream_url`: canonical source repository or project site
- `license_spdx`: verified SPDX identifier, or `NOASSERTION` until checked
- `license_verified_at`: date of last license verification
- `maintenance_checked_at`: date of last maintenance check
- `integration_status`: planned, experimental, or verified
- `supported_clients`: Claude Code, Codex, Antigravity, or empty until tested
- `notes`: short neutral description and limitations

## Important boundary

“Every open-source tool” is not a finite or maintainable target: new projects appear daily, repositories are renamed or archived, and licenses change. The sustainable goal is a broad, searchable, community-maintained catalog with transparent verification and a repeatable contribution process.
