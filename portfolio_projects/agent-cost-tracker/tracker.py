"""Provider-neutral agent step and cost recorder; pricing is opt-in."""
from dataclasses import dataclass, asdict
from time import perf_counter
from typing import Callable, Any

@dataclass
class StepRecord:
    name: str
    elapsed_seconds: float
    input_tokens: int | None
    output_tokens: int | None
    estimated_cost: float | None
    success: bool

class AgentTracker:
    def __init__(self, input_price_per_million: float | None = None, output_price_per_million: float | None = None):
        self.input_price = input_price_per_million
        self.output_price = output_price_per_million
        self.records: list[StepRecord] = []

    def run(self, name: str, fn: Callable[..., Any], *args, input_tokens: int | None = None, output_tokens: int | None = None, **kwargs):
        start = perf_counter()
        success = False
        try:
            result = fn(*args, **kwargs)
            success = True
            return result
        finally:
            elapsed = perf_counter() - start
            cost = None
            if input_tokens is not None and output_tokens is not None and self.input_price is not None and self.output_price is not None:
                cost = (input_tokens * self.input_price + output_tokens * self.output_price) / 1_000_000
            self.records.append(StepRecord(name, elapsed, input_tokens, output_tokens, cost, success))

    def summary(self) -> dict:
        return {"steps": [asdict(x) for x in self.records], "step_count": len(self.records),
                "total_elapsed_seconds": sum(x.elapsed_seconds for x in self.records),
                "total_estimated_cost": (sum(x.estimated_cost for x in self.records if x.estimated_cost is not None)
                                         if any(x.estimated_cost is not None for x in self.records) else None)}
