"""Assessment report data structures."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone

from .fingerprint import ServerFingerprint
from probes.base_probe import ProbeResult


@dataclass(slots=True)
class Finding:
    name: str
    category: str
    severity: str
    confidence: float
    score: int
    weight: int
    notes: list[str] = field(default_factory=list)
    evidence: dict[str, str] = field(default_factory=dict)


@dataclass(slots=True)
class AssessmentReport:
    target: str
    created_at: str
    server: str
    backend: str
    risk_score: int
    confidence: str
    executive_summary: str
    recommendation: str
    fingerprint: ServerFingerprint
    findings: list[Finding] = field(default_factory=list)
    notes: list[str] = field(default_factory=list)
    appendix: list[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "target": self.target,
            "target_url": self.target,
            "created_at": self.created_at,
            "server": self.server,
            "backend": self.backend,
            "risk_score": self.risk_score,
            "confidence": self.confidence,
            "executive_summary": self.executive_summary,
            "recommendation": self.recommendation,
            "fingerprint": asdict(self.fingerprint),
            "findings": [asdict(finding) for finding in self.findings],
            "notes": list(self.notes),
            "appendix": list(self.appendix),
        }


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def finding_from_probe(result: ProbeResult) -> Finding:
    if result.score >= 3:
        severity = "high"
    elif result.score == 2:
        severity = "medium"
    elif result.score == 1:
        severity = "low"
    else:
        severity = "info"
    return Finding(
        name=result.name,
        category=result.category,
        severity=severity,
        confidence=result.confidence,
        score=result.score,
        weight=result.weight,
        notes=list(result.notes),
        evidence=dict(result.evidence),
    )