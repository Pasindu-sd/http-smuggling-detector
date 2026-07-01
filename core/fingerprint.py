"""Server fingerprinting helpers."""

from __future__ import annotations

from dataclasses import dataclass, field

from .client import ResponseSnapshot


@dataclass(slots=True)
class ServerFingerprint:
    server: str | None
    backend: str | None
    technologies: list[str] = field(default_factory=list)
    hints: list[str] = field(default_factory=list)


def fingerprint_response(response: ResponseSnapshot) -> ServerFingerprint:
    headers = {key.lower(): value for key, value in response.headers.items()}
    technologies: list[str] = []
    hints: list[str] = []

    server = headers.get("server")
    if server:
        technologies.append(server)
        hints.append(f"Server header present: {server}")

    powered_by = headers.get("x-powered-by")
    if powered_by:
        technologies.append(powered_by)
        hints.append(f"X-Powered-By header present: {powered_by}")

    if "via" in headers:
        hints.append(f"Proxy chain detected: {headers['via']}")

    if "cf-ray" in headers:
        technologies.append("Cloudflare")

    backend: str | None = None
    if any(token in (server or "").lower() for token in ("apache", "httpd")):
        backend = "Possible Apache"
    elif any(token in (server or "").lower() for token in ("nginx", "envoy", "varnish")):
        backend = "Possible origin behind reverse proxy"
    elif any(token in (powered_by or "").lower() for token in ("php", "asp.net", "express")):
        backend = f"Possible {powered_by} application"

    return ServerFingerprint(server=server, backend=backend, technologies=technologies, hints=hints)