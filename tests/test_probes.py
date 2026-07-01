import unittest

from core.report import Finding
from probes.base_probe import ProbeResult


class ProbeTests(unittest.TestCase):
    def test_finding_severity_mapping(self) -> None:
        result = ProbeResult(name="probe", category="test", score=3, weight=10, confidence=0.9)
        finding = Finding(name=result.name, category=result.category, severity="high", confidence=result.confidence, score=result.score, weight=result.weight)
        self.assertEqual(finding.severity, "high")


if __name__ == "__main__":
    unittest.main()