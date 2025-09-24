from __future__ import annotations

from typing import List

from pydantic import BaseModel, Field


class LogRow(BaseModel):
    """EVM log row captured from a transaction receipt."""

    tx_hash: str = Field(..., description="Transaction hash this log belongs to")
    idx: int = Field(..., description="Zero-based log index in the receipt")
    address: str = Field(..., description="Emitter contract address")
    topics: List[str] = Field(default_factory=list, description="List of indexed topics as hex strings")
    data: str = Field(..., description="Hex-encoded log data blob")


__all__ = ["LogRow"]
