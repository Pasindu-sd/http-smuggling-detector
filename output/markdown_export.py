"""Markdown exporter for assessment reports."""

from __future__ import annotations

from core.report import AssessmentReport


class MarkdownExporter:
    def export(self, report: AssessmentReport) -> str:
        lines = [
            "# HTTP Smuggling Assessment",
            "",
            "## Executive Summary",
            "",
            report.executive_summary,
            "",
            f"Risk Score: {report.risk_score}/100",
            f"Confidence: {report.confidence}",
            f"Recommendation: {report.recommendation}",
            "",
            "## Target Information",
            f"- Target: {report.target}",
            f"- Server: {report.server}",
            f"- Backend: {report.backend}",
            "",
            "## Observed Behaviors",
        ]

        if report.findings:
            for finding in report.findings:
                lines.append(f"- {finding.name} ({finding.severity})")
                lines.extend(f"  - {note}" for note in finding.notes)
        else:
            lines.append("- No confirmed vulnerability was identified.")

        if report.notes:
            lines.extend(["", "## Evidence"])
            lines.extend(f"- {note}" for note in report.notes)

        if report.appendix:
            lines.extend(["", "## Appendix"])
            lines.extend(f"- {entry}" for entry in report.appendix)

        return "\n".join(lines).rstrip() + "\n"