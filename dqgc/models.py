from __future__ import annotations

from enum import Enum
from pydantic import BaseModel, Field


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


class Finding(BaseModel):
    rule_id: str = Field(..., description="Stable identifier of the rule/check")
    title: str
    severity: Severity
    message: str
    recommendation: str