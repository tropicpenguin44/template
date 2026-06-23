"""Starter HTTP client helper for adopted projects.

Optional dependency:
- requests

Copy this file into project `src/` only when the adopted project needs it.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Mapping, MutableMapping, Optional

import requests


@dataclass(frozen=True)
class HttpClientConfig:
    base_url: str
    timeout_seconds: float = 30.0
    default_headers: Mapping[str, str] = field(default_factory=dict)
    bearer_token: Optional[str] = None


class HttpRequestError(RuntimeError):
    """Raised when an HTTP request fails or returns a non-success status."""


class HttpClient:
    """Small HTTP wrapper for scaffolded external API integrations."""

    def __init__(
        self,
        config: HttpClientConfig,
        *,
        session: Optional[requests.Session] = None,
    ) -> None:
        self._config = config
        self._session = session or requests.Session()

    def get(
        self,
        path: str,
        *,
        params: Optional[Mapping[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
    ) -> Any:
        return self._request("GET", path, params=params, headers=headers)

    def post(
        self,
        path: str,
        *,
        json_body: Optional[Mapping[str, Any]] = None,
        headers: Optional[Mapping[str, str]] = None,
    ) -> Any:
        return self._request("POST", path, json=json_body, headers=headers)

    def _request(
        self,
        method: str,
        path: str,
        **kwargs: Any,
    ) -> Any:
        request_headers: MutableMapping[str, str] = dict(self._config.default_headers)
        request_headers.update(kwargs.pop("headers", {}) or {})

        if self._config.bearer_token:
            request_headers.setdefault(
                "Authorization",
                f"Bearer {self._config.bearer_token}",
            )

        url = f"{self._config.base_url.rstrip('/')}/{path.lstrip('/')}"

        try:
            response = self._session.request(
                method=method,
                url=url,
                headers=request_headers,
                timeout=self._config.timeout_seconds,
                **kwargs,
            )
            response.raise_for_status()
        except requests.RequestException as exc:
            raise HttpRequestError(f"{method} {url} failed: {exc}") from exc

        if not response.content:
            return None

        content_type = response.headers.get("Content-Type", "")
        if "application/json" in content_type.lower():
            return response.json()
        return response.text
