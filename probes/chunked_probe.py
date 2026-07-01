"""Chunked encoding checks."""

from __future__ import annotations

from .base_probe import BaseProbe, ProbeContext, ProbeResult


class ChunkedProbe(BaseProbe):
    name = "chunked-encoding"
    category = "framing"

    def run(self, context: ProbeContext) -> ProbeResult:
        response = context.client.post(
            path=context.target_path,
            headers={"Transfer-Encoding": "chunked"},
            data="0\r\n\r\n",
        )
        notes = ["Chunked request probe completed."]
        score = 0

        if response.status_code >= 400:
            score += 1
            notes.append("Server rejected the chunked framing probe.")

        return ProbeResult(
            name=self.name,
            category=self.category,
            score=score,
            weight=16,
            confidence=0.5,
            notes=notes,
            evidence={"status": str(response.status_code), "preview": response.body_preview},
        )