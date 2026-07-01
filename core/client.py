"""HTTP client wrapper used by the detector."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

import urllib3

import requests


@dataclass(slots=True)
class ResponseSnapshot:
    """Normalized response data used by probes and reporting."""

    url: str
    status_code: int
    http_version: str
    headers: dict[str, str]
    body_preview: str
    elapsed_ms: float
    content_length: int


class HTTPClient:
    """Small session-aware wrapper around requests."""

    def __init__(
        self,
        base_url: str,
        timeout: float = 8.0,
        verify_tls: bool = True,
        default_headers: Mapping[str, str] | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.verify_tls = verify_tls
        if not verify_tls:
            urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
        self.session = requests.Session()
        self.session.headers.update(
            {
                "User-Agent": "http-smuggling-detector/1.0",
                "Accept": "*/*",
                "Connection": "keep-alive",
            }
        )
        if default_headers:
            self.session.headers.update(default_headers)

    def request(
        self,
        method: str,
        path: str = "/",
        headers: Mapping[str, str] | None = None,
        data: Any = None,
        allow_redirects: bool = False,
    ) -> ResponseSnapshot:
        url = f"{self.base_url}{path if path.startswith('/') else '/' + path}"
        response = self.session.request(
            method=method,
            url=url,
            headers=dict(headers or {}),
            data=data,
            timeout=self.timeout,
            allow_redirects=allow_redirects,
            verify=self.verify_tls,
        )
        content = response.content or b""
        preview = content[:256].decode(errors="replace")
        raw_version = getattr(getattr(response, "raw", None), "version", None)
        http_version = {10: "HTTP/1.0", 11: "HTTP/1.1", 20: "HTTP/2.0"}.get(raw_version, "HTTP/1.1")
        return ResponseSnapshot(
            url=response.url,
            status_code=response.status_code,
            http_version=http_version,
            headers={key: value for key, value in response.headers.items()},
            body_preview=preview,
            elapsed_ms=round(response.elapsed.total_seconds() * 1000, 2),
            content_length=len(content),
        )

    def get(self, path: str = "/", headers: Mapping[str, str] | None = None) -> ResponseSnapshot:
        return self.request("GET", path=path, headers=headers)

    def post(
        self,
        path: str = "/",
        headers: Mapping[str, str] | None = None,
        data: Any = None,
    ) -> ResponseSnapshot:
        return self.request("POST", path=path, headers=headers, data=data)