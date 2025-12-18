from __future__ import annotations

from typing import Iterable, List

import pandas as pd

from dqgc.checks import DataCheck
from dqgc.models import Finding, Severity


class DuplicateRowsCheck(DataCheck):
    def __init__(self, subset: List[str] | None = None):
        self.subset = subset  # None = full row duplicates

    @property
    def rule_id(self) -> str:
        return "DQ.DUPLICATE_ROWS"

    def run(self, data: pd.DataFrame) -> Iterable[Finding]:
        df = data
        dup_mask = df.duplicated(subset=self.subset, keep=False)
        count = int(dup_mask.sum())

        if count > 0:
            cols = self.subset or list(df.columns)

            duplicated_keys_info = ""
            if self.subset and len(self.subset) == 1:
                key = self.subset[0]
                dup_keys = sorted(df.loc[dup_mask, key].dropna().unique().tolist())
                duplicated_keys_info = f" Duplicated {key} values: {dup_keys}."

            yield Finding(
                rule_id=self.rule_id,
                title="Duplicate rows detected",
                severity=Severity.HIGH,
                message=f"Found {count} duplicated row(s) considering columns: {cols}.{duplicated_keys_info}",
                recommendation="Identify the business key, deduplicate upstream, or enforce uniqueness constraints.",
            )
