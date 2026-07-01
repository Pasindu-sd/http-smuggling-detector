"""Safe, minimally invasive probes that combine passive HTTP behavior checks."""

from __future__ import annotations

from .base_probe import BaseProbe, ProbeContext, ProbeResult


class SafeProbe(BaseProbe):
    name = "safe-http-heuristics"
    category = "http-fingerprint"

    def run(self, context: ProbeContext) -> ProbeResult:
        baseline = context.baseline
        headers = {key.lower(): value for key, value in baseline.headers.items()}
        notes: list[str] = []
        evidence: dict[str, str] = {}
        score = 0

        server = headers.get("server")
        if server:
            score += 2
            notes.append(f"Server banner exposed: {server}.")
            evidence["server"] = server

        via = headers.get("via")
        if via:
            score += 2
            notes.append(f"Reverse proxy chain detected via {via}.")
            evidence["via"] = via

        connection = headers.get("connection", "").lower()
        if connection == "keep-alive":
            score += 1
            notes.append("Keep-Alive behavior is consistent with a proxy or edge cache layer.")
            evidence["connection"] = connection

        transfer_encoding = headers.get("transfer-encoding")
        if transfer_encoding:
            score += 1
            notes.append(f"Transfer-Encoding observed on baseline response: {transfer_encoding}.")
            evidence["transfer_encoding"] = transfer_encoding

        http_version = getattr(context.baseline, "http_version", "unknown")
        if http_version:
            evidence["http_version"] = str(http_version)

        return ProbeResult(
            name=self.name,
            category=self.category,
            score=score,
            weight=18,
            confidence=0.55 if score else 0.25,
            notes=notes or ["No strong passive fingerprinting signals were observed."],
            evidence=evidence,
        )