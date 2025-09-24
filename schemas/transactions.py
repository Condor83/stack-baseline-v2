from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class TransactionRow(BaseModel):
    """Normalized representation of an on-chain transaction."""

    hash: str = Field(..., description="Hex-encoded transaction hash")
    block_number: int = Field(..., description="Block number that included the transaction")
    from_address: str = Field(..., description="Sender address in checksum or lowercase format")
    to_address: Optional[str] = Field(None, description="Recipient address or null for contract creation")
    value: int = Field(..., description="Transfer value in wei")
    input: str = Field(..., description="Hex-encoded call data payload")
    status: str = Field(..., description="Execution status flag as reported by the RPC provider")
    timestamp: datetime = Field(..., description="Block timestamp in UTC")


__all__ = ["TransactionRow"]
