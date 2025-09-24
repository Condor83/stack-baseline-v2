from __future__ import annotations

from typing import Dict

from rich.console import Console

console = Console()


def ingest_single_transaction(tx_hash: str) -> Dict[str, str]:
    """Stub ingest for a single transaction hash."""
    console.log("[ingest] Simulating single transaction fetch", tx_hash)
    return {"tx_hash": tx_hash, "status": "fetched"}


def ingest_wallet(address: str) -> Dict[str, str]:
    """Stub ingest for an entire wallet."""
    console.log("[ingest] Simulating wallet scan", address)
    return {"wallet": address, "status": "queued"}
