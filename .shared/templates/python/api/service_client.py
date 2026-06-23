"""Starter API-specific client for adopted projects.

Optional dependency:
- requests

Copy this file into project `src/` only when the adopted project needs it.
"""

from __future__ import annotations

from typing import Any, Mapping, Optional

from http_client import HttpClient, HttpClientConfig


class ExampleServiceClient:
    """Example external service client built on top of the scaffold HTTP helper."""

    def __init__(
        self,
        *,
        base_url: str,
        api_token: str,
        timeout_seconds: float = 30.0,
    ) -> None:
        self._client = HttpClient(
            HttpClientConfig(
                base_url=base_url,
                timeout_seconds=timeout_seconds,
                default_headers={"Accept": "application/json"},
                bearer_token=api_token,
            )
        )

    def get_resource(
        self,
        resource_id: str,
        *,
        include_metadata: bool = False,
    ) -> Mapping[str, Any]:
        response = self._client.get(
            f"/resources/{resource_id}",
            params={"include_metadata": str(include_metadata).lower()},
        )
        if not isinstance(response, dict):
            raise ValueError("Expected a JSON object response for get_resource")
        return response

    def create_resource(
        self,
        payload: Mapping[str, Any],
        *,
        request_id: Optional[str] = None,
    ) -> Mapping[str, Any]:
        headers = {"X-Request-ID": request_id} if request_id else None
        response = self._client.post(
            "/resources",
            json_body=payload,
            headers=headers,
        )
        if not isinstance(response, dict):
            raise ValueError("Expected a JSON object response for create_resource")
        return response
