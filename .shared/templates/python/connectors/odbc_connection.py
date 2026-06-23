"""Starter ODBC connectivity helper for adopted projects.

Optional dependency:
- pyodbc

Copy this file into project `src/` only when the adopted project needs it.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Optional

import pyodbc


@dataclass(frozen=True)
class OdbcConnectionConfig:
    driver: str
    server: str
    database: str
    uid: Optional[str] = None
    pwd: Optional[str] = None
    trusted_connection: bool = False
    encrypt: bool = True
    trust_server_certificate: bool = False

    def to_connection_string(self) -> str:
        parts = [
            f"DRIVER={{{self.driver}}}",
            f"SERVER={self.server}",
            f"DATABASE={self.database}",
            f"Encrypt={'yes' if self.encrypt else 'no'}",
            (
                "TrustServerCertificate=yes"
                if self.trust_server_certificate
                else "TrustServerCertificate=no"
            ),
        ]
        if self.trusted_connection:
            parts.append("Trusted_Connection=yes")
        else:
            if not self.uid or not self.pwd:
                raise ValueError("uid and pwd are required when trusted_connection is False")
            parts.append(f"UID={self.uid}")
            parts.append(f"PWD={self.pwd}")
        return ";".join(parts)


def connect(config: OdbcConnectionConfig, *, autocommit: bool = False) -> pyodbc.Connection:
    return pyodbc.connect(config.to_connection_string(), autocommit=autocommit)