import unittest

from core.client import ResponseSnapshot
from core.detector import Detector
from probes.base_probe import ProbeResult


class FakeClient:
    def __init__(self) -> None:
        self.calls: list[tuple[str, str]] = []

    def get(self, path: str = "/", headers=None):
        self.calls.append(("GET", path))
        return ResponseSnapshot(
            url="https://example.com/",
            status_code=200,
            http_version="HTTP/1.1",
            headers={"Server": "Example"},
            body_preview="ok",
            elapsed_ms=50.0,
            content_length=2,
        )

    def post(self, path: str = "/", headers=None, data=None):
        self.calls.append(("POST", path))
        return ResponseSnapshot(
            url="https://example.com/",
            status_code=400,
            http_version="HTTP/1.1",
            headers={"Server": "Example"},
            body_preview="bad request",
            elapsed_ms=60.0,
            content_length=11,
        )


class FakeProbe:
    name = "fake"
    category = "test"

    def __init__(self, score: int) -> None:
        self.score = score

    def run(self, context):
        return ProbeResult(
            name=self.name,
            category=self.category,
            score=self.score,
            weight=10,
            confidence=0.5,
            notes=["probe"],
            evidence={},
        )


class DetectorTests(unittest.TestCase):
    def test_detector_builds_report_from_probes(self) -> None:
        detector = Detector(target_url="https://example.com", client=FakeClient(), probes=[FakeProbe(2), FakeProbe(1)])
        report = detector.run()
        self.assertGreater(report.risk_score, 0)
        self.assertIn(report.confidence, {"Low", "Medium", "High"})
        self.assertEqual(report.server, "Example")
        self.assertEqual(len(report.findings), 2)


if __name__ == "__main__":
    unittest.main()