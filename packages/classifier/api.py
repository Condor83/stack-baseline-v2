from __future__ import annotations

from typing import Dict

from rich.console import Console

console = Console()


def classify_transaction(tx_hash: str) -> Dict[str, str]:
    """Stub classifier returning a placeholder label."""
    console.log("[classifier] Classifying transaction", tx_hash)
    return {"tx_hash": tx_hash, "classification": "transfer", "confidence": 0.42}
