"""Command-line entry point for http-smuggling-detector."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from core.banner import BANNER
from core.detector import Detector
from core.logger import configure_logging
from core.report import AssessmentReport
from output.html_export import HTMLExporter
from output.json_export import JSONExporter
from output.markdown_export import MarkdownExporter


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="http-smuggling-detector",
        description="Assess HTTP request parsing ambiguity indicators in a safe, non-destructive way.",
    )
    parser.add_argument("target", nargs="?", help="Target URL, for example https://example.com/")
    parser.add_argument("--url", dest="url", help="Target URL to assess.")
    parser.add_argument("--timeout", type=float, default=8.0, help="Request timeout in seconds.")
    parser.add_argument("--verify-tls", action="store_true", default=False, help="Verify TLS certificates.")
    parser.add_argument("--output", default="markdown", help="Report format (json, markdown, html) or output file path.")
    parser.add_argument("--report-file", type=Path, help="Write the rendered report to this file.")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging.")
    return parser


def export_report(report: AssessmentReport, output_path: Path, output_format: str) -> None:
    exporters = {
        "json": JSONExporter(),
        "markdown": MarkdownExporter(),
        "html": HTMLExporter(),
    }
    rendered = exporters[output_format].export(report)
    output_path.write_text(rendered, encoding="utf-8")


def render_report(report: AssessmentReport, output_format: str) -> str:
    exporters = {
        "json": JSONExporter(),
        "markdown": MarkdownExporter(),
        "html": HTMLExporter(),
    }
    return exporters[output_format].export(report)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    target = args.url or args.target
    if not target:
        parser.error("one target URL is required via --url or a positional argument")

    output_format = args.output if args.output in {"json", "markdown", "html"} else "markdown"

    configure_logging(verbose=args.verbose)
    detector = Detector(target_url=target, timeout=args.timeout, verify_tls=args.verify_tls)
    report = detector.run()

    if args.report_file:
        export_report(report, args.report_file, output_format)
    elif args.output in {"json", "markdown", "html"}:
        print(BANNER)
        print("\nScanning...\n")
        print(render_report(report, output_format))
    else:
        export_report(report, Path(args.output), output_format)

    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))