from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, Field


class LotOpen(BaseModel):
    """Represents an open acquisition lot for FIFO/LIFO style accounting."""

    lot_id: str = Field(..., description="Deterministic lot identifier")
    wallet_address: str = Field(..., description="Owning wallet address")
    asset: str = Field(..., description="Asset symbol or contract address")
    quantity: Decimal = Field(..., description="Quantity still open in the lot")
    unit_cost_usd: Decimal = Field(..., description="Cost per unit in USD")
    opened_at: datetime = Field(..., description="Timestamp when the lot was opened")
    tx_hash: str = Field(..., description="Transaction hash that opened the lot")


class LotClose(BaseModel):
    """Closing movement for an existing lot with realized PnL."""

    lot_id: str = Field(..., description="Identifier of the lot being closed")
    wallet_address: str = Field(..., description="Owning wallet address")
    asset: str = Field(..., description="Asset symbol or contract address")
    quantity: Decimal = Field(..., description="Quantity closed in the event")
    proceeds_usd: Decimal = Field(..., description="Proceeds from the sale in USD")
    realized_pnl_usd: Decimal = Field(..., description="Realized profit or loss in USD")
    closed_at: datetime = Field(..., description="Timestamp of the closing transaction")
    tx_hash: str = Field(..., description="Transaction hash that triggered the close")
    notes: Optional[str] = Field(None, description="Optional commentary for audit trails")


__all__ = ["LotOpen", "LotClose"]
