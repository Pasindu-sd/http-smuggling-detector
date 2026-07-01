"""Analyze probe responses and derive likely smuggling indicators."""

from __future__ import annotations

from dataclasses import dataclass

from probes.base_probe import ProbeResult


@dataclass(slots=True)
class AnalysisOutcome:
    risk_score: int
    confidence: str
    executive_summary: str
    recommendation: str
    notes: list[str]
    appendix: list[str]


def analyze_probe_results(results: list[ProbeResult]) -> AnalysisOutcome:
    weighted_points = 0
    total_weight = 0
    supporting_signals = 0
    notes: list[str] = []
    appendix: list[str] = []

    for result in results:
        weighted_points += result.score * result.weight
        total_weight += result.weight
        if result.score > 0:
            supporting_signals += 1
        notes.extend(result.notes)
        appendix.append(f"{result.name}: score={result.score}, weight={result.weight}, confidence={result.confidence:.2f}")

    if total_weight:
        risk_score = min(100, round((weighted_points / (total_weight * 5)) * 100))
    else:
        risk_score = 0

    if supporting_signals >= 4 or risk_score >= 70:
        confidence = "High"
    elif supporting_signals >= 2 or risk_score >= 35:
        confidence = "Medium"
    else:
        confidence = "Low"

    if risk_score >= 70:
        executive_summary = "Several behaviors were observed that may warrant manual investigation."
        recommendation = "Manual verification recommended."
    elif risk_score >= 35:
        executive_summary = "Mixed behavior was observed and should be triaged by a security engineer."
        recommendation = "Review proxy and backend parsing behavior under controlled conditions."
    elif risk_score > 0:
        executive_summary = "A small number of weak indicators were observed."
        recommendation = "Monitor and retest after configuration changes."
    else:
        executive_summary = "No confirmed vulnerability was identified."
        recommendation = "No immediate action required beyond routine baseline validation."

    return AnalysisOutcome(
        risk_score=risk_score,
        confidence=confidence,
        executive_summary=executive_summary,
        recommendation=recommendation,
        notes=notes,
        appendix=appendix,
    )