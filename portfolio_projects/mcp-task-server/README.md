# MCP Task Server

A small MCP server exposing `add_task`, `list_tasks`, and `complete_task`. The storage layer is SQLite and can be tested without installing an MCP SDK.

## Run

```bash
python -m pip install 'mcp>=1.0,<2'
python server.py
```

The MCP SDK's Streamable HTTP transport is used. For remote use, deploy behind a public HTTPS reverse proxy and add authentication at the hosting/gateway layer. Set `TASK_DB_PATH` to persistent storage. Do not expose this demo to the public internet with real personal data or without access controls. Confirm the current client setup instructions against official MCP and client documentation before connecting.

## Quick storage test

```python
from server import add_task, list_tasks, complete_task
item = add_task('Follow up on application')
complete_task(item['id'])
print(list_tasks())
```
