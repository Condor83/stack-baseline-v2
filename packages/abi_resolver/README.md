# ABI Resolver Package

ABI resolution bridges the gap between raw bytecode and structured semantics. This package is responsible for sourcing verified contract interfaces so the decoder layer can interpret method selectors, event signatures, and proxy layouts. For PRD-1 we provide logging stubs that let the CLI demonstrate flow control while keeping the conversation anchored in future behavior. The interfaces are intentionally slim so they remain compatible with async httpx calls to Etherscan, Sourcify, and public registry fallbacks.

## Responsibilities

* Accept contract addresses handed off from ingest or decoders and determine which data source (Etherscan verified contract, Sourcify metadata, or 4byte/openchain signatures) should be queried.
* Cache successful lookups using msgpack to avoid redundant HTTP traffic, keeping results keyed by chain ID + address.
* Surface ABI fragments as Python dictionaries/JSON that conform to a shared schema so downstream decoders can trust field names and types.
* Track provenance ("etherscan", "sourcify", "registry") for transparency and future conflict resolution logic.

## Inputs & Outputs

Inputs are EVM contract addresses and optional chain identifiers. Outputs will be canonical ABI definitions plus provenance metadata. Under the current stub the package simply echoes the address and a `source="stub"` flag, making it safe to unit test without network access.

## Hello world

```python
from packages.abi_resolver import resolve_contract

metadata = resolve_contract("0xfeedfeed...")
print(metadata)
```

The call prints a log message tagged `[abi]` and returns a dictionary that callers can use to validate wiring until the real resolver ships.
