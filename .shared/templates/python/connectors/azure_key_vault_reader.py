"""Starter Azure Key Vault reader for adopted projects.

Optional dependencies:
- azure-identity
- azure-keyvault-secrets

Copy this file into project `src/` only when the adopted project needs it.
"""

from __future__ import annotations

from typing import Optional

from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient


class AzureKeyVaultReader:
    """Small wrapper around SecretClient for secret reads."""

    def __init__(self, vault_url: str, credential: Optional[DefaultAzureCredential] = None) -> None:
        self._client = SecretClient(
            vault_url=vault_url,
            credential=credential or DefaultAzureCredential(),
        )

    def get_secret(self, name: str, *, version: Optional[str] = None) -> str:
        secret = self._client.get_secret(name=name, version=version)
        return secret.value
