"""Main detection engine."""

from __future__ import annotations

from dataclasses import dataclass, field

import requests

from core.client import HTTPClient
from core.fingerprint import ServerFingerprint, fingerprint_response
from core.report import AssessmentReport, finding_from_probe, now_iso
from core.response_analyzer import analyze_probe_results
from probes.base_probe import ProbeContext, ProbeResult
from probes.connection_probe import ConnectionProbe
from probes.safe_probe import SafeProbe
from probes.timing_probe import TimingProbe


@dataclass(slots=True)
class Detector:
    target_url: str
    timeout: float = 8.0
    verify_tls: bool = True
    client: HTTPClient | None = None
    probes: list = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.client is None:
            self.client = HTTPClient(self.target_url, timeout=self.timeout, verify_tls=self.verify_tls)
        if not self.probes:
            self.probes = [SafeProbe(), ConnectionProbe(), TimingProbe()]

    def run(self) -> AssessmentReport:
        assert self.client is not None
        try:
            baseline = self.client.get("/")
        except requests.exceptions.RequestException as exc:
            return AssessmentReport(
                target=self.target_url,
                created_at=now_iso(),
                server="Unknown",
                backend="Unknown",
                risk_score=0,
                confidence="Low",
                executive_summary="The target could not be reached, so the assessment did not complete.",
                recommendation="Verify the target URL, DNS resolution, network access, and TLS settings, then rerun the assessment.",
                fingerprint=ServerFingerprint(server=None, backend=None),
                findings=[],
                notes=[f"Connection error: {exc!s}"],
                appendix=[],
            )
        fingerprint = fingerprint_response(baseline)
        context = ProbeContext(client=self.client, baseline=baseline)

        probe_results: list[ProbeResult] = []
        for probe in self.probes:
            try:
                probe_results.append(probe.run(context))
            except Exception as exc:  # pragma: no cover - defensive guard for live targets
                probe_results.append(
                    ProbeResult(
                        name=getattr(probe, "name", probe.__class__.__name__),
                        category=getattr(probe, "category", "unknown"),
                        score=0,
                        confidence=0.0,
                        notes=[f"Probe failed: {exc!s}"],
                        evidence={},
                    )
                )

        outcome = analyze_probe_results(probe_results)
        findings = [finding_from_probe(result) for result in probe_results if result.score > 0]

        return AssessmentReport(
            target=self.target_url,
            created_at=now_iso(),
            server=fingerprint.server or "Unknown",
            backend=fingerprint.backend or "Unknown",
            risk_score=outcome.risk_score,
            confidence=outcome.confidence,
            executive_summary=outcome.executive_summary,
            recommendation=outcome.recommendation,
            fingerprint=fingerprint,
            findings=findings,
            notes=outcome.notes,
            appendix=outcome.appendix,
        )