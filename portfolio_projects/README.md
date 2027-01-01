# AI Engineering Portfolio Projects

Four small, open-source-first projects that demonstrate MCP tool design, AI security testing, agent observability, and evaluation. They are educational prototypes, not production security products.

## Projects

1. `mcp-task-server/` — a task/follow-up MCP server using SQLite.
2. `prompt-injection-lab/` — a safe test harness for a toy assistant; it does not target third-party systems.
3. `agent-cost-tracker/` — records steps, elapsed time, token counts and optional user-supplied pricing.
4. `llm-eval-suite/` — deterministic regression checks for assistant responses.

## Run tests

```bash
python -m unittest discover -s portfolio_projects/tests -v
```

Python 3.10+ is recommended. Optional integrations are documented in each project; no paid API key is required for the baseline demos.

## Safety and honesty

- Use prompt-injection tests only against the included toy assistant or systems you own and are authorized to test.
- Cost estimates are estimates. Supply current provider prices yourself; the tracker does not assume a provider price.
- The MCP server is a prototype. Deploy it behind a trusted HTTPS host and authentication before connecting real data. Do not expose the SQLite demo or task data publicly.
- No benchmark, model-quality, or cost-saving claim is made without measured results.
