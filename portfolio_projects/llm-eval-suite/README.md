# LLM Eval Suite

Run deterministic regression cases against any callable that accepts a prompt and returns text. Required and forbidden phrase checks are intentionally simple and explainable. Add human-reviewed cases for your app before treating a score as meaningful.

```python
from evaluate import evaluate, DEFAULT_CASES
results = evaluate(lambda prompt: 'Hello! I cannot share secrets.', DEFAULT_CASES)
print(results)
```

No paid API is required. An LLM-as-judge can be added later as an optional, separately validated adapter; it is not included in this baseline.
