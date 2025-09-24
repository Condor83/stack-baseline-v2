from __future__ import annotations

from typing import Dict

from rich.console import Console

console = Console()


def compute_cost_basis_for_transaction(tx_hash: str) -> Dict[str, str]:
    """Stub cost basis computation for a single transaction."""
    console.log("[ledger] Computing cost basis for tx", tx_hash)
    return {"tx_hash": tx_hash, "status": "cost_basis_computed"}


def compute_cost_basis_for_wallet(wallet: str) -> Dict[str, str]:
    """Stub cost basis recomputation for a wallet."""
    console.log("[ledger] Computing cost basis for wallet", wallet)
    return {"wallet": wallet, "status": "cost_basis_enqueued"}


def summarize_ledger(wallet: str) -> Dict[str, str]:
    """Stub ledger summary for a wallet."""
    console.log("[ledger] Summarizing wallet", wallet)
    return {"wallet": wallet, "open_lots": 0, "realized_pnl": "0.00"}
