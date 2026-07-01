"""Duplicate-style header consistency checks."""

from __future__ import annotations

from .base_probe import BaseProbe, ProbeContext, ProbeResult


class DuplicateProbe(BaseProbe):
    name = "duplicate-header-consistency"
    category = "header-consistency"

    def run(self, context: ProbeContext) -> ProbeResult:
        response = context.client.get(path=context.target_path, headers={"X-Duplicate-Check": "a, a"})
        notes = ["Duplicate-style header handling observed through a benign sentinel header."]
        score = 0
        if response.status_code >= 500:
            score += 1
            notes.append("Server error suggests fragile header parsing.")

        return ProbeResult(
            name=self.name,
            category=self.category,
            score=score,
            weight=10,
            confidence=0.25,
            notes=notes,
            evidence={"status": str(response.status_code)},
        )