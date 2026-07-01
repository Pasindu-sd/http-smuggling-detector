"""JSON exporter for assessment reports."""

from __future__ import annotations

import json

from core.report import AssessmentReport


class JSONExporter:
    def export(self, report: AssessmentReport) -> str:
        return json.dumps(report.to_dict(), indent=2, sort_keys=True)