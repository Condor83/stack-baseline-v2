from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Iterator

DATA_DIR = Path("data")
DB_PATH = DATA_DIR / "portfolio.db"

TABLE_DEFINITIONS = {
    "transactions": """
        CREATE TABLE IF NOT EXISTS transactions (
            hash TEXT PRIMARY KEY,
            block_number INTEGER,
            from_address TEXT,
            to_address TEXT,
            value INTEGER,
            input TEXT,
            status TEXT,
            timestamp TEXT
        )
    """,
    "receipts": """
        CREATE TABLE IF NOT EXISTS receipts (
            hash TEXT PRIMARY KEY,
            gas_used INTEGER,
            effective_gas_price INTEGER,
            FOREIGN KEY(hash) REFERENCES transactions(hash)
        )
    """,
    "logs": """
        CREATE TABLE IF NOT EXISTS logs (
            tx_hash TEXT,
            idx INTEGER,
            address TEXT,
            topics TEXT,
            data TEXT,
            PRIMARY KEY (tx_hash, idx),
            FOREIGN KEY(tx_hash) REFERENCES transactions(hash)
        )
    """,
    "classifications": """
        CREATE TABLE IF NOT EXISTS classifications (
            tx_hash TEXT PRIMARY KEY,
            type TEXT,
            confidence REAL,
            details TEXT,
            FOREIGN KEY(tx_hash) REFERENCES transactions(hash)
        )
    """,
    "cost_basis": """
        CREATE TABLE IF NOT EXISTS cost_basis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            asset TEXT,
            quantity TEXT,
            unit_cost_usd TEXT,
            gas_usd TEXT,
            slippage_usd TEXT,
            tx_hash TEXT
        )
    """,
    "lots": """
        CREATE TABLE IF NOT EXISTS lots (
            lot_id TEXT PRIMARY KEY,
            wallet_address TEXT,
            asset TEXT,
            quantity TEXT,
            unit_cost_usd TEXT,
            opened_at TEXT,
            tx_hash TEXT
        )
    """,
    "pnl": """
        CREATE TABLE IF NOT EXISTS pnl (
            wallet_address TEXT,
            as_of TEXT,
            realized_pnl_usd TEXT,
            unrealized_pnl_usd TEXT,
            cost_basis_usd TEXT,
            market_value_usd TEXT,
            PRIMARY KEY (wallet_address, as_of)
        )
    """,
}


def get_db_path() -> Path:
    """Return the absolute path to the portfolio database."""
    return DB_PATH.resolve()


def init_db() -> None:
    """Create the SQLite database and required tables if they do not exist."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        for ddl in TABLE_DEFINITIONS.values():
            conn.execute(ddl)
        conn.commit()


def iter_tables() -> Iterator[str]:
    """Yield known table names."""
    return iter(TABLE_DEFINITIONS.keys())


__all__ = ["get_db_path", "init_db", "iter_tables"]
