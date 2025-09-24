from __future__ import annotations

from typing import Dict

from rich.console import Console

console = Console()


def decode_transaction(tx_hash: str) -> Dict[str, str]:
    """Stub decoder returning a canned result."""
    console.log("[decoder] Decoding transaction", tx_hash)
    return {"tx_hash": tx_hash, "decoded": "transfer"}
