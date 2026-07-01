# http-smuggling-detector

Detect indicators of HTTP request parsing inconsistencies and generate a professional assessment report.

## Quick start

```bash
pip install -r requirements.txt
python http_smuggling_detector.py --url https://example.com --output markdown
python http_smuggling_detector.py --url https://example.com --output html --report-file report.html
```

The tool is designed for defensive assessment. It compares a baseline response with a small set of safe and minimally invasive probes, then renders a commercial-style report with a weighted risk score and confidence band.

## Features

- Object-oriented design with type hints
- Structured logging
- Unit tests
- Configuration files
- GitHub Actions for linting and testing
- Pre-commit hooks
- Semantic versioning
- JSON, Markdown, and HTML report exporters

## Responsible Use

Use this project only on systems you are authorized to assess. It is built to signal possible HTTP request parsing inconsistencies, not to exploit them.

## Project Architecture

- `core/`: client, fingerprinting, analysis, reporting, and logging
- `probes/`: safe probes that contribute weighted evidence
- `output/`: report exporters
- `config/`: default runtime configuration
- `docs/`: methodology and architecture notes

## Limitations

- This tool does not prove exploitability.
- Network behavior can vary across CDNs, WAFs, and reverse proxies.
- Results should be treated as investigation guidance, not a final security verdict.

## Roadmap

- v1.0: HTTP fingerprinting, safe behavioral probes, HTML/JSON reports
- v2.0: Plugin architecture, custom rule engine, report templates
- v3.0: Multi-target scanning, dashboard, REST API, Docker image
