# Metrics Package

The metrics package distills ledger outputs into investor-friendly analytics: time-weighted returns (TWR), internal rate of return (XIRR), APY curves, drawdown statistics, and custom KPIs requested by downstream dashboards or LLM agents. Our PRD-1 target is to align responsibilities, capture interfaces, and keep the CLI wiring alive through predictable stubs.

## Responsibilities

* Query the ledger for realized and unrealized PnL, outstanding lots, and valuation history.
* Compute standardized performance metrics (TWR, XIRR, APY) while gracefully handling irregular cash flows and missing price data.
* Produce deterministic results so repeated runs over the same dataset yield identical metrics, a prerequisite for auditability.
* Offer aggregation hooks (per wallet, per asset, portfolio-wide) and expose ready-to-serialize payloads for dashboards or reporting APIs.

## Inputs & Outputs

Inputs will be wallet identifiers, time ranges, and references to persisted ledger snapshots. Outputs are JSON-serializable dictionaries or Pydantic models summarizing the requested KPIs. The current stub returns `{ "wallet": ..., "twr": "0.00", "xirr": "0.00", "apy": "0.00" }`, acting as a contract placeholder while we finalize the underlying math.

## Hello world

```python
from packages.metrics import compute_metrics

summary = compute_metrics("0xwallet...")
print(summary)
```

Executing this code logs a `[metrics]` message and prints the stubbed metrics dictionary, verifying the package wiring is ready for future numeric implementations.
