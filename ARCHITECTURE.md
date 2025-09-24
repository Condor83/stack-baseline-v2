# Architecture Overview

The backend follows a linear data processing pipeline that emphasizes determinism and well-defined contracts between packages. The initial release focuses on wiring the CLI to drive the major phases without implementing external integrations. The same flow will be reused by dashboards and agents once richer functionality lands.

```mermaid
sequenceDiagram
    participant CLI as CLI
    participant ING as Ingest
    participant ABI as ABI Resolver
    participant DEC as Decoders
    participant CLA as Classifier
    participant PRI as Pricing
    participant LED as Ledger
    participant MET as Metrics

    CLI->>ING: Fetch tx / wallet payload(s)
    ING-->>ABI: Request verified ABI metadata
    ABI-->>DEC: Provide contract interface
    DEC-->>CLA: Emit normalized intents
    CLA-->>PRI: Request valuations & gas costs
    PRI-->>LED: Post cost basis entries
    LED-->>MET: Update wallet level KPIs
    MET-->>CLI: Present aggregated analytics
```

Each package respects a downstream-only dependency rule: ingest depends on schemas, decoders depend on ingest + schemas, and so on. Communication uses the shared Pydantic models located in `/schemas`, which also output JSON Schema files for external validation and documentation.
