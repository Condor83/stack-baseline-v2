from __future__ import annotations

import os
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable, List, Sequence

import typer
from dotenv import dotenv_values, load_dotenv
from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table

from packages.classifier import classify_transaction
from packages.ingest import ingest_single_transaction, ingest_wallet
from packages.ledger import (
    compute_cost_basis_for_transaction,
    compute_cost_basis_for_wallet,
    summarize_ledger,
)
from packages.metrics import compute_metrics
from packages.pricing import price_asset

from .db import get_db_path, init_db

try:
    from prompt_toolkit.shortcuts import radiolist_dialog
except ImportError:  # pragma: no cover - prompt_toolkit is a runtime dependency
    radiolist_dialog = None  # type: ignore


APP_VERSION = "0.1.0"
console = Console()
ROOT_DIR = Path(__file__).resolve().parents[2]
CACHE_FILE = ROOT_DIR / "data" / "cache.msgpack"


@dataclass
class MenuEntry:
    key: str
    label: str
    handler: Callable[[], None]


def prompt_menu(title: str, items: Sequence[tuple[str, str]]) -> str:
    """Render a menu that supports arrow keys (prompt-toolkit) with a numeric fallback."""
    if radiolist_dialog and sys.stdout.isatty():
        result = radiolist_dialog(
            title=title,
            text="Use arrow keys or enter the number of your selection.",
            values=[(key, label) for key, label in items],
        ).run()
        if result is not None:
            return result
    table = Table(title=title, show_header=True, header_style="bold magenta")
    table.add_column("#", style="cyan", width=4)
    table.add_column("Option", style="white")
    for idx, (_, label) in enumerate(items, start=1):
        table.add_row(str(idx), label)
    console.print(table)
    choice = Prompt.ask("Enter choice", choices=[str(i) for i in range(1, len(items) + 1)])
    selected_idx = int(choice) - 1
    return items[selected_idx][0]


def run_stub(description: str, func: Callable[..., object], *args: object) -> None:
    """Display a spinner while executing the stub handler, then print the output."""
    with console.status(f"[bold green]{description}...", spinner="dots"):
        result = func(*args)
    console.print(f"[green]OK[/green] {description} complete")
    if result is not None:
        console.print(result)


def ensure_db() -> None:
    init_db()
    console.log("Database ready", get_db_path())


def handle_ingest() -> None:
    items = [
        ("single", "Single transaction"),
        ("wallet", "Wallet"),
        ("back", "Back"),
    ]
    choice = prompt_menu("Ingest", items)
    if choice == "single":
        tx_hash = Prompt.ask("Enter transaction hash")
        run_stub("Ingesting transaction", ingest_single_transaction, tx_hash)
    elif choice == "wallet":
        address = Prompt.ask("Enter wallet address")
        run_stub("Ingesting wallet", ingest_wallet, address)


def handle_classification() -> None:
    items = [
        ("single", "Single transaction"),
        ("wallet", "Wallet (range)"),
        ("back", "Back"),
    ]
    choice = prompt_menu("Classification", items)
    if choice == "single":
        tx_hash = Prompt.ask("Enter transaction hash")
        run_stub("Classifying transaction", classify_transaction, tx_hash)
    elif choice == "wallet":
        address = Prompt.ask("Enter wallet address")
        run_stub("(stub) Classifying wallet range", lambda value: {"wallet": value, "status": "queued"}, address)


def handle_cost_basis() -> None:
    items = [
        ("tx", "Compute for transaction"),
        ("wallet", "Compute for wallet"),
        ("back", "Back"),
    ]
    choice = prompt_menu("Cost Basis", items)
    if choice == "tx":
        tx_hash = Prompt.ask("Enter transaction hash")
        asset = Prompt.ask("Asset symbol", default="ETH")
        run_stub("Fetching reference price", price_asset, asset)
        run_stub("Computing cost basis", compute_cost_basis_for_transaction, tx_hash)
    elif choice == "wallet":
        address = Prompt.ask("Enter wallet address")
        run_stub("Recomputing wallet cost basis", compute_cost_basis_for_wallet, address)


def handle_ledger() -> None:
    address = Prompt.ask("Enter wallet address")
    run_stub("Summarizing ledger", summarize_ledger, address)


def handle_metrics() -> None:
    address = Prompt.ask("Enter wallet address")
    run_stub("Computing metrics", compute_metrics, address)


def format_bytes(size: int) -> str:
    if size <= 0:
        return "0 B"
    units = ["B", "KB", "MB", "GB", "TB"]
    for unit in units:
        if size < 1024 or unit == units[-1]:
            return f"{size:.1f} {unit}" if unit != "B" else f"{size} {unit}"
        size = size / 1024
    return f"{size:.1f} TB"


def cache_size() -> int:
    return CACHE_FILE.stat().st_size if CACHE_FILE.exists() else 0


def handle_settings() -> None:
    dotenv_path = ROOT_DIR / ".env"
    values = dotenv_values(dotenv_path) if dotenv_path.exists() else {}
    table = Table(title="Environment", show_header=True, header_style="bold blue")
    table.add_column("Key", style="cyan", no_wrap=True)
    table.add_column("Value", style="white")
    for key in ("ETHERSCAN_API_KEY", "RPC_URL", "CHAIN_ID"):
        value = values.get(key) or os.getenv(key) or "<unset>"
        masked = value if key != "ETHERSCAN_API_KEY" else ("***" if value not in (None, "<unset>", "") else "<unset>")
        table.add_row(key, masked)
    console.print(table)

    db_table = Table(title="Storage", show_header=False)
    db_table.add_row("DB Path", str(get_db_path()))
    db_table.add_row("Cache Size", format_bytes(cache_size()))
    console.print(db_table)


def run_menu(entries: Iterable[MenuEntry]) -> None:
    entry_map = {entry.key: entry for entry in entries}
    items = [(entry.key, entry.label) for entry in entries]
    while True:
        choice = prompt_menu("Portfolio", items)
        if choice == "exit":
            console.print("Goodbye!")
            return
        entry = entry_map.get(choice)
        if entry:
            entry.handler()


def cli() -> None:
    """Entry point for the CLI."""
    load_dotenv()
    ensure_db()

    menu_entries: List[MenuEntry] = [
        MenuEntry("ingest", "Ingest", handle_ingest),
        MenuEntry("classify", "Classify", handle_classification),
        MenuEntry("cost", "Cost Basis", handle_cost_basis),
        MenuEntry("ledger", "Ledger & PnL", handle_ledger),
        MenuEntry("metrics", "Metrics", handle_metrics),
        MenuEntry("settings", "Settings", handle_settings),
        MenuEntry("exit", "Exit", lambda: None),
    ]

    run_menu(menu_entries)


def run() -> None:
    args = sys.argv[1:]
    if not args:
        cli()
        return
    if args[0] in {"--version", "-V"}:
        console.print(APP_VERSION)
        return
    typer.run(cli)


if __name__ == "__main__":
    run()
