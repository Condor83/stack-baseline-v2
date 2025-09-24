# Ingest Package

The ingest package owns the outermost layer of data acquisition for any EVM wallet or transaction under analysis. Long term it will orchestrate RPC calls, Etherscan queries, batched log fetches, and persistence of normalized transaction artifacts. During PRD-1 the implementation is intentionally minimal, providing deterministic stubs that the CLI can call while we lock in schemas and the surrounding plumbing. Keeping a predictable contract at this stage means downstream decoders and classifiers can build against stable payloads even before the network work is bolted on.

## Responsibilities

* Coordinate fetching of transaction lists (`txlist`, internal transfers, token transfers) and persist them into the shared SQLite tables defined in `/schemas/transactions.py`.
* Manage pagination and rate limits from Etherscan-style APIs, while falling back to RPC batch calls for completeness.
* Expose async-friendly entry points so later iterations can take advantage of httpx concurrency.
* Normalize raw responses into the `TransactionRow`, `ReceiptRow`, and `LogRow` models before forwarding them downstream.
* Emit metrics and structured logs for observability, enabling deterministic replay and cache warm-up.

## Inputs & Outputs

Inputs today are developer-provided transaction hashes or wallet addresses. Outputs are dictionaries mirroring the schema fields; in future releases they will be batched inserts into SQLite and msgpack caches. Every function must be idempotent: re-running ingestion for the same wallet should not duplicate database rows.

## Hello world

```python
from packages.ingest import ingest_single_transaction

stub = ingest_single_transaction("0xabc123...")
print(stub)
```

Running the snippet logs a Rich message and returns a dictionary with the hash and a `status=fetched` flag, confirming the pipeline wiring without touching any live endpoints.
