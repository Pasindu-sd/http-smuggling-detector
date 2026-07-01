"""Connection-behavior checks."""

from __future__ import annotations

from .base_probe import BaseProbe, ProbeContext, ProbeResult


class ConnectionProbe(BaseProbe):
    name = "connection-behavior"
    category = "connection"

    def run(self, context: ProbeContext) -> ProbeResult:
        response = context.client.get(path=context.target_path, headers={"Connection": "close"})
        notes = ["Observed connection-oriented response headers."]
        score = 0
        response_headers = {key.lower(): value for key, value in response.headers.items()}

        if response_headers.get("connection", "").lower() == "close":
            score += 1
            notes.append("Server explicitly closes the connection on request.")

        return ProbeResult(
            name=self.name,
            category=self.category,
            score=score,
            weight=14,
            confidence=0.35,
            notes=notes,
            evidence={"connection": response_headers.get("connection", "")},
        )