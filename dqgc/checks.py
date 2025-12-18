from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Iterable

from dqgc.models import Finding


class DataCheck(ABC):
    """
    Base class for all data quality / governance checks.
    """

    @property
    @abstractmethod
    def rule_id(self) -> str:
        """Stable identifier for the check"""
        raise NotImplementedError

    @abstractmethod
    def run(self, data) -> Iterable[Finding]:
        """
        Execute the check on the given data source and
        return zero or more findings.
        """
        raise NotImplementedError
