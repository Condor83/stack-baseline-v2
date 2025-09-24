from __future__ import annotations

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, Field


class PnlSnapshot(BaseModel):
    """Represents metrics derived from current and historical cost basis."""

    wallet_address: str = Field(..., description="Wallet address the snapshot belongs to")
    as_of: datetime = Field(..., description="Timestamp the snapshot was computed")
    realized_pnl_usd: Decimal = Field(..., description="Cumulative realized PnL in USD")
    unrealized_pnl_usd: Decimal = Field(..., description="Unrealized PnL in USD")
    cost_basis_usd: Decimal = Field(..., description="Cumulative cost basis in USD")
    market_value_usd: Decimal = Field(..., description="Current market value in USD")


__all__ = ["PnlSnapshot"]
