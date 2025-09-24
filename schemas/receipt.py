from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field

from .log import LogRow


class ReceiptRow(BaseModel):
    """Transaction receipt enriched with decoded logs."""

    hash: str = Field(..., description="Transaction hash")
    gas_used: int = Field(..., description="Total gas consumed")
    effective_gas_price: int = Field(..., description="Effective gas price in wei")
    logs: List[LogRow] = Field(default_factory=list, description="Ordered list of log entries")


__all__ = ["ReceiptRow"]
