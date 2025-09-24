# CLI Package

The CLI package houses the interactive command surface for the portfolio stack. It wraps the downstream packages behind a Typer application so engineers can quickly exercise ingest, classification, pricing, ledger, and metrics workflows as they come online. The design goal is to keep the entry point brutally small (\<=300 LOC) while still offering a pleasant user experience with arrow-key navigation, Rich styling, and responsive feedback spinners that mirror the eventual long-running tasks.

## Responsibilities

* bootstrap environment configuration by loading `.env` and verifying the SQLite schema lives at `data/portfolio.db`;
* coordinate top-level orchestration: ingesting a single transaction/hash, scanning a wallet, kicking off classification, recomputing cost basis, summarising ledger state, and surfacing metrics stubs;
* present state visibility through a `Settings` view that echoes resolved environment keys, database path, and cache size so that operators understand what context they are working against.

All menu entries delegate to downstream stubs (`packages.ingest.api`, `packages.classifier.api`, etc.) which makes it simple to replace them with real implementations in later milestones. The CLI never mutates external state directly—it relies on the packages it calls to remain idempotent.

## Inputs & Outputs

Inputs: Typer command arguments / interactive prompts, `.env` variables, and lightweight user-provided identifiers (transaction hashes, wallet addresses, asset tickers).

Outputs: Rich-rendered tables, status spinners, and dictionaries echoing stub responses. Nothing is persisted to screen readers beyond what the downstream packages return.

## Hello world

```bash
poetry install
poetry run portfolio --version
poetry run portfolio
```

When the menu appears, press the arrow keys (or type a number) to select `Settings`. The CLI will display a table similar to the screenshot below:

```
??????????????????????????
? Key          ? Value   ?
??????????????????????????
? ETHERSCAN... ? <unset> ?
? RPC_URL      ? <unset> ?
? CHAIN_ID     ? 1       ?
??????????????????????????
```

Close the dialog to return to the root menu and exit with `Esc` or by picking the `Exit` option.
