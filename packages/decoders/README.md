# Decoders Package

Decoders translate raw transaction input data and logs into human-readable intents. They sit downstream from ingestion and ABI resolution, combining ABI metadata with signature registries to label transfers, swaps, liquidity events, and bespoke protocol interactions. In PRD-1 we maintain lightweight stubs so higher layers can be validated without embedding protocol-specific logic too early. The module boundaries established here ensure later additions (ERC20, Uniswap V2/V3, curve-style routers) remain tidy and under the 300 LOC per file guardrail.

## Responsibilities

* Accept normalized `TransactionRow`, `ReceiptRow`, and ABI documents, producing structured payloads that identify the action (transfer, approval, swap, liquidity add/remove, etc.).
* Provide stateless helper functions so results stay deterministic and cache-friendly.
* Surface decoding confidence and fallback indicators that the classifier can reason about when constructing final labels.
* Operate strictly downstream from `ingest` and `abi_resolver`, never reaching back into HTTP calls directly.

## Inputs & Outputs

Inputs include transaction hashes, decoded ABI fragments, and log arrays. Outputs will be dictionaries and pydantic models capturing decoded intents, asset movements, and intermediate hints (e.g., "probable Uniswap V2 swap"). During PRD-1, `decode_transaction` returns a simple dictionary confirming the stub executed.

## Hello world

```python
from packages.decoders import decode_transaction

result = decode_transaction("0xbeef...")
print(result)
```

The helper logs a `[decoder]` entry via Rich and returns `{"tx_hash": ..., "decoded": "transfer"}`, providing a predictable handshake for CLI experiments and tests.
