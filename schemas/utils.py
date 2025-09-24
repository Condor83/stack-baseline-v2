from __future__ import annotations

import json
from pathlib import Path
from typing import Type

from pydantic import BaseModel

SCHEMAS_DIR = Path(__file__).parent / "json"


def ensure_schema_dir() -> Path:
    """Ensure the schema output directory exists and return the path."""
    SCHEMAS_DIR.mkdir(parents=True, exist_ok=True)
    return SCHEMAS_DIR


def export_schema(model: Type[BaseModel], filename: str) -> Path:
    """Write the model schema to a JSON file and return the written path."""
    ensure_schema_dir()
    output_path = SCHEMAS_DIR / filename
    schema_json = json.dumps(model.model_json_schema(), indent=2)
    output_path.write_text(schema_json, encoding="utf-8")
    return output_path
