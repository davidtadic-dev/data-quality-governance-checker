from __future__ import annotations

from pydantic import BaseModel


class AppConfig(BaseModel):
    input_type: str  # "csv" | "sql"
    source: str      # path or connection string
