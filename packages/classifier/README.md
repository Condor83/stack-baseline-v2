# Classifier Package

The classifier layer turns decoded events into end-user labels that power dashboards, alerts, and ledger logic. It sits between decoders and pricing, collapsing the many-to-many relationship between protocol interactions and accounting primitives into a normalized contract defined in `/schemas/classification.py`. With PRD-1 the priority is to expose clear extension points while delivering a stub that keeps the CLI menu functional.

## Responsibilities

* Consume decoded transaction payloads and heuristics, returning a `Classification` object with type, confidence, and contextual details suitable for persistence.
* Blend multiple signals: direct method detection, balance differentials, liquidity pool metadata, and heuristics from external datasets.
* Remain deterministic—every run over the same inputs must produce identical classifications to avoid ledger drift.
* Emit structured logs that will later feed metrics and monitoring systems.

## Inputs & Outputs

Inputs are transaction hashes (or richer decoded bundles in future revisions). Outputs are dictionaries or Pydantic models that mirror the `Classification` schema. The PRD-1 stub returns a placeholder transfer classification with a `confidence` score so downstream consumers can verify plumbing without real heuristics.

## Hello world

```python
from packages.classifier import classify_transaction

label = classify_transaction("0xdeadbeef...")
print(label)
```

Running the snippet prints a `[classifier]` log entry and produces `{"tx_hash": ..., "classification": "transfer"}` to prove the pathways are wired and remain ready for deeper rule engines.
