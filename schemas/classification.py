from __future__ import annotations

from typing import Any, Dict

from pydantic import BaseModel, Field


class Classification(BaseModel):
    """Classifier output describing the inferred transaction intent."""

    type: str = Field(..., description="Canonical operation type, e.g. transfer or swap")
    confidence: float = Field(..., ge=0.0, le=1.0, description="Confidence score between 0 and 1")
    details: Dict[str, Any] = Field(default_factory=dict, description="Supplemental attributes from heuristic analysis")


__all__ = ["Classification"]
