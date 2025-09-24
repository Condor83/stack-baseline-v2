from __future__ import annotations

from decimal import Decimal
from typing import Dict

from rich.console import Console

console = Console()


def price_asset(asset: str) -> Dict[str, Decimal]:
    """Stub pricing service returning a made-up USD price."""
    console.log("[pricing] Fetching price for", asset)
    return {"asset": asset, "price_usd": Decimal("123.45")}
