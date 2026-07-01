"""Header-based ambiguity checks."""

from __future__ import annotations

from .base_probe import BaseProbe, ProbeContext, ProbeResult


class HeaderProbe(BaseProbe):
    name = "cl-te-te-cl-ambiguity"
    category = "http-parsing"

    def run(self, context: ProbeContext) -> ProbeResult:
        cl_te_headers = {
            "Content-Length": "4",
            "Transfer-Encoding": "chunked",
        }
        te_cl_headers = {
            "Transfer-Encoding": "chunked",
            "Content-Length": "4",
        }
        cl_te_response = context.client.post(path=context.target_path, headers=cl_te_headers, data="0\r\n\r\n")
        te_cl_response = context.client.post(path=context.target_path, headers=te_cl_headers, data="0\r\n\r\n")
        notes: list[str] = []
        score = 0

        if cl_te_response.status_code >= 400:
            score += 1
            notes.append(f"CL.TE probe produced HTTP {cl_te_response.status_code}.")

        if te_cl_response.status_code >= 400:
            score += 1
            notes.append(f"TE.CL probe produced HTTP {te_cl_response.status_code}.")

        if cl_te_response.status_code != context.baseline.status_code:
            score += 1
            notes.append("CL.TE response status differs from baseline request.")

        if te_cl_response.status_code != context.baseline.status_code:
            score += 1
            notes.append("TE.CL response status differs from baseline request.")

        if cl_te_response.content_length != context.baseline.content_length:
            score += 1
            notes.append("CL.TE response size differs from baseline request.")

        if te_cl_response.content_length != context.baseline.content_length:
            score += 1
            notes.append("TE.CL response size differs from baseline request.")

        if abs(cl_te_response.elapsed_ms - te_cl_response.elapsed_ms) > 250:
            score += 1
            notes.append("CL.TE and TE.CL timing diverge meaningfully.")

        return ProbeResult(
            name=self.name,
            category=self.category,
            score=score,
            weight=22,
            confidence=0.65,
            notes=notes or ["CL.TE and TE.CL ambiguity probe completed without strong anomalies."],
            evidence={
                "cl_te_status": str(cl_te_response.status_code),
                "te_cl_status": str(te_cl_response.status_code),
                "cl_te_body": cl_te_response.body_preview,
                "te_cl_body": te_cl_response.body_preview,
            },
        )