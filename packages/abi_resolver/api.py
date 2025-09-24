from __future__ import annotations

from typing import Dict

from rich.console import Console

console = Console()


def resolve_contract(address: str) -> Dict[str, str]:
    """Stub resolver that pretends to return ABI metadata."""
    console.log("[abi] Resolving contract", address)
    return {"address": address, "source": "stub"}
