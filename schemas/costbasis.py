from __future__ import annotations

from decimal import Decimal

from pydantic import BaseModel, Field


class CostBasis(BaseModel):
    """Cost basis entry for a token amount including ancillary fees."""

    asset: str = Field(..., description="Asset symbol or contract address")
    quantity: Decimal = Field(..., description="Token amount as a decimal value")
    unit_cost_usd: Decimal = Field(..., description="Unit acquisition price in USD")
    gas_usd: Decimal = Field(Decimal("0"), description="Gas fees incurred in USD")
    slippage_usd: Decimal = Field(Decimal("0"), description="Estimated slippage impact in USD")


__all__ = ["CostBasis"]
