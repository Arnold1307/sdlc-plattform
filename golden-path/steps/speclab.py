"""Schritt 1: SpecLab – Ticket, Werkstatt, Spec, Freigabe, factory-spec Export."""

from __future__ import annotations

import json
import uuid
import http.cookiejar
import urllib.error
import urllib.request
from typing import Any


DEFAULT_PROJECT = "00000000-0000-0000-0000-000000000001"
DEMO_PASSWORD = "golden-path-demo"


class SpeclabClient:
    def __init__(self, base_url: str, timeout: float = 90.0) -> None:
        self.base = base_url.rstrip("/")
        self.timeout = timeout
        self.cj = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(self.cj))

    def _csrf(self) -> str | None:
        for c in self.cj:
            if c.name == "XSRF-TOKEN":
                return c.value
        return None

    def request(
        self,
        method: str,
        path: str,
        data: Any = None,
        *,
        headers: dict[str, str] | None = None,
        accept: str | None = None,
        bearer: str | None = None,
        raw: bool = False,
    ) -> tuple[int, Any]:
        h = dict(headers or {})
        body: bytes | None = None
        if data is not None:
            body = json.dumps(data).encode("utf-8")
            h.setdefault("Content-Type", "application/json")
        csrf = self._csrf()
        if csrf:
            h["X-XSRF-TOKEN"] = csrf
        if accept:
            h["Accept"] = accept
        if bearer:
            h["Authorization"] = f"Bearer {bearer}"
        req = urllib.request.Request(self.base + path, data=body, headers=h, method=method)
        try:
            with self.opener.open(req, timeout=self.timeout) as resp:
                text = resp.read().decode("utf-8")
                if raw:
                    return resp.status, text
                if not text:
                    return resp.status, {}
                try:
                    return resp.status, json.loads(text)
                except json.JSONDecodeError:
                    return resp.status, text
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"SpecLab {method} {path} HTTP {exc.code}: {detail}") from exc
        except urllib.error.URLError as exc:
            raise RuntimeError(f"Schritt 1 (SpecLab): nicht erreichbar ({exc})") from exc

    def sse(self, method: str, path: str, data: Any = None) -> str:
        body = b"null" if data is None else json.dumps(data).encode("utf-8")
        h = {
            "Accept": "text/event-stream",
            "Content-Type": "application/json",
        }
        csrf = self._csrf()
        if csrf:
            h["X-XSRF-TOKEN"] = csrf
        req = urllib.request.Request(self.base + path, data=body, headers=h, method=method)
        try:
            with self.opener.open(req, timeout=self.timeout) as resp:
                return resp.read().decode("utf-8")
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"SpecLab SSE {method} {path} HTTP {exc.code}: {detail}") from exc

    def login(self, username: str, password: str) -> dict:
        self.request("GET", "/api/auth/status")
        status, body = self.request("POST", "/api/auth/login", {"username": username, "password": password})
        if status != 200:
            raise RuntimeError(f"SpecLab Login fehlgeschlagen: {body}")
        return body if isinstance(body, dict) else {}


def create_approve_export(
    speclab_url: str,
    *,
    admin_user: str = "gp-admin",
    admin_password: str = "golden-path-admin",
    demo_password: str = DEMO_PASSWORD,
    title: str = "Passwort zuruecksetzen",
    trace_id: str | None = None,
) -> dict:
    """Legt Spec an, holt DEV+PO-Freigabe, exportiert factory-spec/v1 Markdown."""
    trace_id = trace_id or uuid.uuid4().hex
    client = SpeclabClient(speclab_url)

    client.login(admin_user, admin_password)
    status, ticket = client.request(
        "POST",
        "/api/tickets",
        {
            "title": title,
            "type": "Story",
            "priority": "MEDIUM",
            "description": "Golden Path Demo – Passwort per E-Mail-Link zuruecksetzen",
        },
    )
    key = ticket["key"]
    client.request("POST", "/api/work-items/from-ticket", {"ticketKey": key})
    status, workshop = client.request("POST", f"/api/work-items/{key}/workshop")
    sid = workshop["id"]
    client.sse("POST", f"/api/workshops/{sid}/next")
    status, view = client.request("GET", f"/api/workshops/{sid}")
    qid = view.get("pendingQuestionId")
    if not qid:
        raise RuntimeError("SpecLab Werkstatt: keine Frage nach /next")
    client.sse("POST", f"/api/workshops/{sid}/answers", {"questionId": qid, "text": "Zeit sparen"})
    client.sse("POST", f"/api/work-items/{key}/spec")
    status, spec = client.request("GET", f"/api/work-items/{key}/spec")
    vid = spec["id"]
    client.request(
        "POST",
        f"/api/specs/{vid}/submit",
        {"confirmWarnings": True, "overrideReason": "Golden Path Demo"},
    )
    status, wi = client.request("GET", f"/api/work-items/{key}")
    feature_id = wi["id"]

    # Gate 1 verlangt Reviewer und PO; den Export-Token stellt DEV separat aus.
    for user in ("rita", "paul"):
        voter = SpeclabClient(speclab_url)
        voter.login(user, demo_password)
        voter.request(
            "POST",
            f"/api/features/{feature_id}/workflow/approve",
            {"decision": "APPROVED", "comment": None},
        )

    status, approved = client.request("GET", f"/api/work-items/{key}/spec")
    if not isinstance(approved, dict) or approved.get("status") != "APPROVED":
        status, approved = client.request("GET", f"/api/specs/{vid}")
        if not isinstance(approved, dict) or approved.get("status") != "APPROVED":
            wf = client.request("GET", f"/api/features/{feature_id}/workflow")[1]
            raise RuntimeError(
                f"SpecLab Spec nicht APPROVED (status={approved.get('status') if isinstance(approved, dict) else approved}); workflow={wf}"
            )

    exporter = SpeclabClient(speclab_url)
    exporter.login("tom", demo_password)
    status, token_body = exporter.request(
        "POST",
        "/api/tokens",
        {"name": f"gp-export-{trace_id[:8]}", "projectId": DEFAULT_PROJECT, "scopes": ["spec:export"]},
    )
    raw_token = token_body.get("token") if isinstance(token_body, dict) else None
    if not raw_token:
        raise RuntimeError(f"SpecLab Export-Token fehlt: {token_body}")

    # Reiner Bearer-Aufruf ohne Session-Cookies
    export_client = SpeclabClient(speclab_url)
    status, markdown = export_client.request(
        "GET",
        f"/api/export/specs/{vid}/factory-spec",
        bearer=raw_token,
        raw=True,
    )
    if status != 200 or not isinstance(markdown, str) or "factory-spec/v1" not in markdown:
        raise RuntimeError(f"SpecLab factory-spec Export fehlgeschlagen: HTTP {status} {str(markdown)[:300]}")

    return {
        "ticket_key": key,
        "feature_id": feature_id,
        "spec_version_id": vid,
        "markdown": markdown,
        "export_token_prefix": raw_token[:12],
    }
