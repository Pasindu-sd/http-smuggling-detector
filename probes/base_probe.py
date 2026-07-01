"""Base classes for HTTP smuggling assessment probes."""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field

from core.client import HTTPClient, ResponseSnapshot


@dataclass(slots=True)
class ProbeContext:
    client: HTTPClient
    baseline: ResponseSnapshot
    target_path: str = "/"


@dataclass(slots=True)
class ProbeResult:
    name: str
    category: str
    score: int
    weight: int
    confidence: float
    notes: list[str] = field(default_factory=list)
    evidence: dict[str, str] = field(default_factory=dict)


class BaseProbe(ABC):
    name: str
    category: str

    @abstractmethod
    def run(self, context: ProbeContext) -> ProbeResult:
        raise NotImplementedError