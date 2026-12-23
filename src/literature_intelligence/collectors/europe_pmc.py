from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Callable


EUROPE_PMC_BASE_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest"
TRANSIENT_HTTP_STATUSES = {429, 500, 502, 503, 504}


class EuropePMCError(RuntimeError):
    """Base error for Europe PMC connection failures."""


class EuropePMCResponseError(EuropePMCError):
    """Raised when the Europe PMC API returns an unexpected response."""


@dataclass(frozen=True)
class EuropePMCHealth:
    service: str
    status: str
    endpoint: str
    field_count: int
    retrieval_enabled: bool


Transport = Callable[[str, float], bytes]


class EuropePMCClient:
    """Europe PMC API connection without literature-search or ingestion methods."""

    def __init__(
        self,
        *,
        base_url: str = EUROPE_PMC_BASE_URL,
        timeout_seconds: float = 20.0,
        max_attempts: int = 3,
        transport: Transport | None = None,
    ) -> None:
        if max_attempts < 1:
            raise ValueError("max_attempts must be at least 1")
        self.base_url = base_url.rstrip("/")
        self.timeout_seconds = timeout_seconds
        self.max_attempts = max_attempts
        self._transport = transport or self._default_transport

    def health_check(self, *, retrieval_enabled: bool = False) -> EuropePMCHealth:
        """Check API metadata only; never query or retrieve literature records."""
        endpoint = "fields"
        params = urllib.parse.urlencode({"format": "json"})
        url = f"{self.base_url}/{endpoint}?{params}"
        raw = self._request(url)
        try:
            payload = json.loads(raw.decode("utf-8"))
            fields = payload["searchTermList"]["searchTerms"]
            if not isinstance(fields, list) or not fields:
                raise ValueError("empty field list")
        except (UnicodeDecodeError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
            raise EuropePMCResponseError("Invalid Europe PMC fields response") from exc
        return EuropePMCHealth(
            service="Europe PMC",
            status="connected",
            endpoint=url,
            field_count=len(fields),
            retrieval_enabled=retrieval_enabled,
        )

    def _request(self, url: str) -> bytes:
        last_error: Exception | None = None
        for attempt in range(1, self.max_attempts + 1):
            try:
                return self._transport(url, self.timeout_seconds)
            except urllib.error.HTTPError as exc:
                last_error = exc
                if exc.code not in TRANSIENT_HTTP_STATUSES or attempt == self.max_attempts:
                    raise EuropePMCError(f"Europe PMC HTTP error {exc.code}") from exc
            except (urllib.error.URLError, TimeoutError, OSError) as exc:
                last_error = exc
                if attempt == self.max_attempts:
                    raise EuropePMCError("Europe PMC request failed after retries") from exc
            if attempt < self.max_attempts:
                time.sleep(float(2 ** (attempt - 1)))
        raise EuropePMCError("Europe PMC request failed") from last_error

    @staticmethod
    def _default_transport(url: str, timeout_seconds: float) -> bytes:
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/json",
                "User-Agent": "AI-Literature-Intelligence-System/0.1",
            },
            method="GET",
        )
        with urllib.request.urlopen(request, timeout=timeout_seconds) as response:
            return response.read()
