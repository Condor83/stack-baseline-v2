# Ledger Package

The ledger package is the accounting brain of the stack. It will maintain deterministic cost basis lots, realized gains, unrealized exposure, and the artifacts needed to reconcile wallets across time. For PRD-1 we provide thin stubs so the CLI can illustrate expected workflows, while the schemas in `/schemas/lot.py`, `/schemas/costbasis.py`, and `/schemas/pnl.py` define the contracts future iterations must honor.

## Responsibilities

* Consume classified transactions and pricing data to open and close inventory lots under configurable strategies (FIFO, HIFO, etc.).
* Persist cost basis and PnL snapshots into SQLite while staying idempotent even when rerun for the same wallet or block range.
* Provide query helpers that surface open lots, realized events, and valuation breakdowns for dashboards or downstream agents.
* Collaborate closely with the pricing package for currency conversions and with metrics for higher-level KPIs.

## Inputs & Outputs

Inputs include transaction hashes, wallet addresses, `Classification` descriptors, and pricing quotes. Outputs are structured models defined in `schemas.costbasis`, `schemas.lot`, and `schemas.pnl`. The current stubs simply log actions and return dictionaries (e.g., `{ "tx_hash": ..., "status": "cost_basis_computed" }`) so integration tests can assert execution paths without touching real accounting logic.

## Hello world

```python
from packages.ledger import compute_cost_basis_for_transaction, summarize_ledger

print(compute_cost_basis_for_transaction("0xabc..."))
print(summarize_ledger("0xwallet..."))
```

The snippet emits Rich logs prefixed with `[ledger]` and returns deterministic dictionaries, proving that the CLI to ledger handshake works ahead of deeper implementations.
