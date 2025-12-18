from __future__ import annotations
from typing import Iterable
import pandas as pd
from dqgc.checks import DataCheck
from dqgc.models import Finding, Severity


class DateParseCheck(DataCheck):
    def __init__(self, column: str, fmt: str | None = None):
        self.column = column
        self.fmt = fmt  # optional: enforce a specific format

    @property
    def rule_id(self) -> str:
        return "DQ.DATE_PARSE"

    def run(self, data: pd.DataFrame) -> Iterable[Finding]:
        df = data

        if self.column not in df.columns:
            return

        series = df[self.column]

        parsed = pd.to_datetime(series, format=self.fmt, errors="coerce")
        invalid_mask = series.notna() & parsed.isna()
        invalid_count = int(invalid_mask.sum())

        if invalid_count > 0:
            bad_examples = series.loc[invalid_mask].head(5).tolist()
            yield Finding(
                rule_id=self.rule_id,
                title=f"Unparseable dates in column '{self.column}'",
                severity=Severity.HIGH,
                message=f"Column '{self.column}' has {invalid_count} unparseable value(s). Examples: {bad_examples}",
                recommendation="Standardize date formats upstream or parse with a defined format and validation.",
            )
