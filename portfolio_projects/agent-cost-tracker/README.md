# Agent Cost Tracker

Wrap individual agent steps and record runtime, token counts, success/failure, and optional estimated cost. The tracker is provider-neutral and does not guess prices. Pass current pricing values from a provider's published price sheet if you want an estimate.

```python
from tracker import AgentTracker
tracker = AgentTracker(input_price_per_million=0.0, output_price_per_million=0.0)
tracker.run('draft', lambda: 'hello', input_tokens=10, output_tokens=5)
print(tracker.summary())
```

This is an in-memory educational prototype. It does not instrument network traffic or automatically know token usage; the caller supplies token counts.
