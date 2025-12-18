from __future__ import annotations

from typing import Iterable, List

import pandas as pd

from dqgc.checks import DataCheck
from dqgc.models import Finding, Severity


class MissingValuesCheck(DataCheck):
    def __init__(self, columns: List[str] | None = None):
        self.columns = columns  # None = check all columns

    @property
    def rule_id(self) -> str:
        return "DQ.MISSING_VALUES"

    def run(self, data: pd.DataFrame) -> Iterable[Finding]:
        df = data
        cols = self.columns or list(df.columns)

        for col in cols:
            missing = int(df[col].isna().sum())
            if missing > 0:
                yield Finding(
                    rule_id=self.rule_id,
                    title=f"Missing values in column '{col}'",
                    severity=Severity.MEDIUM,
                    message=f"Column '{col}' contains {missing} missing value(s).",
                    recommendation="Investigate upstream source, define defaults, or apply imputation rules.",
                )
