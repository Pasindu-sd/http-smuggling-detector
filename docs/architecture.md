# Architecture

The tool follows a small pipeline:

1. `HTTPClient` establishes a session and captures normalized responses.
2. `Detector` runs a baseline request and executes a probe set.
3. Probe results are scored and folded into an `AssessmentReport`.
4. Exporters render the report as JSON, Markdown, or HTML.

The implementation is intentionally assessment-oriented and avoids exploit payload orchestration.
