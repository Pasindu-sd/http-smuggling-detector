"""Timing-based signal collection."""

from __future__ import annotations

from .base_probe import BaseProbe, ProbeContext, ProbeResult


class TimingProbe(BaseProbe):
    name = "timing-variance"
    category = "timing"

    def run(self, context: ProbeContext) -> ProbeResult:
        baseline_time = context.baseline.elapsed_ms
        probe_response = context.client.get(path=context.target_path, headers={"Cache-Control": "no-cache"})
        delta = probe_response.elapsed_ms - baseline_time

        score = 1 if delta > 500 else 0
        notes = [f"Timing delta against baseline: {delta:.2f} ms."]
        if score:
            notes.append("Large response-time shift may indicate parsing or buffering differences.")

        return ProbeResult(
            name=self.name,
            category=self.category,
            score=score,
            weight=16,
            confidence=0.4,
            notes=notes,
            evidence={"baseline_ms": f"{baseline_time:.2f}", "probe_ms": f"{probe_response.elapsed_ms:.2f}"},
        )