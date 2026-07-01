import unittest

from core.fingerprint import ServerFingerprint
from core.report import AssessmentReport, Finding
from output.json_export import JSONExporter
from output.markdown_export import MarkdownExporter


class ReportTests(unittest.TestCase):
    def test_json_export_contains_key_fields(self) -> None:
        report = AssessmentReport(
            target="https://example.com",
            created_at="2026-07-01T00:00:00+00:00",
            server="nginx",
            backend="Possible Apache",
            risk_score=73,
            confidence="Medium",
            executive_summary="Several behaviors were observed that may warrant manual investigation.",
            recommendation="Manual verification recommended.",
            fingerprint=ServerFingerprint(server="nginx", backend="Possible Apache", technologies=["nginx"], hints=[]),
            findings=[Finding(name="header-ambiguity", category="http-parsing", severity="low", confidence=0.65, score=1, weight=22)],
            notes=["example"],
        )
        payload = JSONExporter().export(report)
        self.assertIn('"target": "https://example.com"', payload)
        self.assertIn('"risk_score": 73', payload)

    def test_markdown_export_mentions_verdict(self) -> None:
        report = AssessmentReport(
            target="https://example.com",
            created_at="2026-07-01T00:00:00+00:00",
            server="Unknown",
            backend="Unknown",
            risk_score=0,
            confidence="Low",
            executive_summary="No confirmed vulnerability was identified.",
            recommendation="No immediate action required beyond routine baseline validation.",
            fingerprint=ServerFingerprint(server=None, backend=None),
        )
        payload = MarkdownExporter().export(report)
        self.assertIn("# HTTP Smuggling Assessment", payload)
        self.assertIn("Risk Score: 0/100", payload)


if __name__ == "__main__":
    unittest.main()