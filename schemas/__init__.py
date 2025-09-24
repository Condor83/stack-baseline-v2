from __future__ import annotations

from typing import Dict, Type

from pydantic import BaseModel

from .classification import Classification
from .costbasis import CostBasis
from .log import LogRow
from .lot import LotClose, LotOpen
from .pnl import PnlSnapshot
from .receipt import ReceiptRow
from .transactions import TransactionRow
from .utils import export_schema

__all__ = [
    "Classification",
    "CostBasis",
    "LogRow",
    "LotClose",
    "LotOpen",
    "PnlSnapshot",
    "ReceiptRow",
    "TransactionRow",
    "export_all_schemas",
]


SCHEMA_TARGETS: Dict[str, Type[BaseModel]] = {
    "transaction_row.json": TransactionRow,
    "receipt_row.json": ReceiptRow,
    "log_row.json": LogRow,
    "classification.json": Classification,
    "cost_basis.json": CostBasis,
    "lot_open.json": LotOpen,
    "lot_close.json": LotClose,
    "pnl_snapshot.json": PnlSnapshot,
}


def export_all_schemas() -> None:
    """Export all schema definitions into the json directory."""
    for filename, model in SCHEMA_TARGETS.items():
        export_schema(model, filename)
