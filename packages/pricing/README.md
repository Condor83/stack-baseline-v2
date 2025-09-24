# Pricing Package

The pricing package anchors monetary values for transactions, tokens, and portfolio snapshots. Ultimate responsibilities include integrating with DefiLlama, CoinGecko, on-chain oracles, and custom fallback logic informed by the classifier. At this bootstrap stage the package exposes a stub so higher layers can demonstrate flow control while we finalize schemas and caching approaches.

## Responsibilities

* Fetch spot prices and historical candles for ERC-20 tokens and native assets, keyed by timestamp and chain ID.
* Merge multiple providers (DefiLlama primary, CoinGecko fallback) with deterministic precedence rules.
* Normalize outputs into well-documented payloads suitable for cost basis calculations and PnL analytics.
* Cache responses in msgpack format for repeated access across classifier, ledger, and metrics packages.
* Surface data lineage (provider name, query latency, timestamp) for observability and debugging.

## Inputs & Outputs

Inputs will include asset symbols, contract addresses, timestamps, and optional chain identifiers. Outputs are dictionaries, Pydantic models, or typed dataclasses representing USD prices and associated metadata. In PRD-1 the stub returns `{ "asset": ..., "price_usd": Decimal("123.45") }`, giving tests a deterministic value to assert against.

## Hello world

```python
from packages.pricing import price_asset

quote = price_asset("ETH")
print(quote)
```

Expect a `[pricing]` log entry followed by the placeholder dictionary. This keeps the function contract explicit now so replacing it with asynchronous HTTP integrations in later PRDs remains straightforward.
