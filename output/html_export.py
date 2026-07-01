"""HTML exporter for assessment reports."""

from __future__ import annotations

from html import escape

from core.report import AssessmentReport


class HTMLExporter:
    def export(self, report: AssessmentReport) -> str:
        finding_rows = "".join(
            f"<li><strong>{escape(finding.name)}</strong> - {escape(finding.severity)}: {escape(' '.join(finding.notes))}</li>"
            for finding in report.findings
        )
        evidence_rows = "".join(f"<li>{escape(note)}</li>" for note in report.notes)
        appendix_rows = "".join(f"<li>{escape(entry)}</li>" for entry in report.appendix)
        if not finding_rows:
            finding_rows = "<li>No confirmed vulnerability was identified.</li>"

        return f"""<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>HTTP Smuggling Assessment</title>
  <style>
    :root {{ --bg: #0b1220; --panel: #101a2d; --text: #e5eefc; --muted: #9fb1d1; --accent: #7cc7ff; }}
    body {{ margin: 0; font-family: Segoe UI, Arial, sans-serif; background: linear-gradient(180deg, var(--bg), #121c31); color: var(--text); }}
    .wrap {{ max-width: 1100px; margin: 0 auto; padding: 32px 20px 48px; }}
    .hero {{ display: grid; gap: 10px; padding: 28px; background: rgba(16,26,45,.9); border: 1px solid rgba(124,199,255,.18); border-radius: 20px; box-shadow: 0 20px 60px rgba(0,0,0,.25); }}
    .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 16px; margin-top: 18px; }}
    .card, .panel {{ background: var(--panel); border: 1px solid rgba(124,199,255,.12); border-radius: 18px; padding: 18px; }}
    h1, h2, h3 {{ margin: 0; }}
    h1 {{ font-size: 2.2rem; }}
    h2 {{ margin: 28px 0 12px; font-size: 1.1rem; letter-spacing: .06em; text-transform: uppercase; color: var(--muted); }}
    p, li {{ color: var(--text); line-height: 1.55; }}
    .metric {{ font-size: 2rem; color: var(--accent); font-weight: 700; }}
    .muted {{ color: var(--muted); }}
    ul {{ margin: 10px 0 0 20px; }}
    .badge {{ display: inline-block; padding: 6px 12px; border-radius: 999px; background: rgba(124,199,255,.15); color: var(--accent); font-weight: 600; }}
  </style>
</head>
<body>
  <div class=\"wrap\">
    <section class=\"hero\">
      <span class=\"badge\">HTTP Smuggling Assessment</span>
      <h1>Executive Summary</h1>
      <p class=\"muted\">{escape(report.executive_summary)}</p>
      <div class=\"grid\">
        <div class=\"card\"><div class=\"muted\">Target</div><div>{escape(report.target)}</div></div>
        <div class=\"card\"><div class=\"muted\">Server</div><div>{escape(report.server)}</div></div>
        <div class=\"card\"><div class=\"muted\">Backend</div><div>{escape(report.backend)}</div></div>
        <div class=\"card\"><div class=\"muted\">Risk Score</div><div class=\"metric\">{report.risk_score}/100</div></div>
        <div class=\"card\"><div class=\"muted\">Confidence</div><div>{escape(report.confidence)}</div></div>
        <div class=\"card\"><div class=\"muted\">Recommendation</div><div>{escape(report.recommendation)}</div></div>
      </div>
    </section>

    <h2>Observed Behaviors</h2>
    <section class=\"panel\"><ul>{finding_rows}</ul></section>

    <h2>Evidence</h2>
    <section class=\"panel\"><ul>{evidence_rows or '<li>No additional evidence was recorded.</li>'}</ul></section>

    <h2>Appendix</h2>
    <section class=\"panel\"><ul>{appendix_rows or '<li>Probe metadata unavailable.</li>'}</ul></section>
  </div>
</body>
</html>
"""