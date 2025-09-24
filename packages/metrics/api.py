from __future__ import annotations

from typing import Dict

from rich.console import Console

console = Console()


def compute_metrics(wallet: str) -> Dict[str, str]:
    """Stub metrics computation returning placeholder KPIs."""
    console.log("[metrics] Computing metrics for", wallet)
    return {"wallet": wallet, "twr": "0.00", "xirr": "0.00", "apy": "0.00"}
