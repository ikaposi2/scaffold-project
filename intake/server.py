#!/usr/bin/env python3
"""Lokale intake-pagina. Leest en schrijft scrum/*.json en docs/businesscase.md."""

from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlparse

HOST = "127.0.0.1"
PORT = 8765

ROOT = Path(__file__).resolve().parents[1]
STATIC = Path(__file__).resolve().parent / "static"
SCRUM = ROOT / "scrum"
DOCS = ROOT / "docs"


def slugify(text: str) -> str:
    s = re.sub(r"[^a-zA-Z0-9]+", "-", text.strip().lower()).strip("-")
    return s or "project"


def read_json(path: Path, default: dict) -> dict:
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def businesscase_md(data: dict) -> str:
    bc = data.get("businesscase", {})
    lines = [
        "# Businesscase",
        "",
        "## Aanleiding en probleem",
        "",
        bc.get("problem", "").strip(),
        "",
        "## Wie de baten realiseert",
        "",
        bc.get("benefitOwner", "").strip(),
        "",
        "## Dekking",
        "",
        f"- Bouw: {bc.get('fundingBuild', '').strip()}",
        f"- Beheer daarna: {bc.get('fundingOps', '').strip()}",
        f"- Wie de dekking geeft: {bc.get('fundingOwner', '').strip()}",
        "",
        "## Wet- en regelgeving en deadlines",
        "",
        bc.get("legal", "").strip() or "_Niet ingevuld._",
        "",
        "## Projectprijs",
        "",
        "De som van de geschatte tokenkosten. Nog leeg na intake.",
        "",
    ]
    return "\n".join(lines)


def board_md(data: dict) -> str:
    board = data.get("board", {})
    return f"tool: {board.get('tool', '')}\nurl: {board.get('url', '')}\n"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args) -> None:
        sys.stderr.write("%s - %s\n" % (self.address_string(), fmt % args))

    def _send(self, code: int, body: bytes, content_type: str) -> None:
        self.send_response(code)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json_response(self, code: int, payload: dict) -> None:
        self._send(code, json.dumps(payload, ensure_ascii=False).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self) -> None:
        path = urlparse(self.path).path
        if path.startswith("/api/"):
            if path == "/api/state":
                intake = read_json(SCRUM / "intake.json", {"status": ""})
                plan = read_json(
                    SCRUM / "initiation-plan.json",
                    {"status": "", "drawings": [], "adrs": [], "note": ""},
                )
                drawings = []
                draw_dir = DOCS / "diagrams" / "excalidraw"
                if draw_dir.is_dir():
                    for png in sorted(draw_dir.glob("*.png")):
                        drawings.append("/files/" + png.relative_to(ROOT).as_posix())
                adrs = []
                adr_dir = DOCS / "adr"
                if adr_dir.is_dir():
                    for adr in sorted(adr_dir.glob("*.md")):
                        if adr.name in {"README.md", "0000-template.md"}:
                            continue
                        adrs.append({"path": adr.relative_to(ROOT).as_posix(), "text": adr.read_text(encoding="utf-8")})
                self._json_response(200, {"intake": intake, "plan": plan, "drawings": drawings, "adrs": adrs})
                return
            self._json_response(404, {"error": "niet gevonden"})
            return
        if path.startswith("/files/"):
            rel = path[len("/files/") :].replace("..", "")
            file_path = (ROOT / rel).resolve()
            if ROOT not in file_path.parents and file_path != ROOT:
                self._json_response(403, {"error": "pad geweigerd"})
                return
            if not file_path.is_file():
                self._json_response(404, {"error": "niet gevonden"})
                return
            ctype = "image/png" if file_path.suffix.lower() == ".png" else "application/octet-stream"
            self._send(200, file_path.read_bytes(), ctype)
            return
        if path == "/" or path == "/index.html":
            file_path = STATIC / "index.html"
        else:
            rel = path.lstrip("/").replace("..", "")
            file_path = STATIC / rel
        if not file_path.is_file():
            self._json_response(404, {"error": "niet gevonden"})
            return
        suffix = file_path.suffix.lower()
        ctype = "text/html; charset=utf-8"
        if suffix == ".js":
            ctype = "application/javascript; charset=utf-8"
        elif suffix == ".css":
            ctype = "text/css; charset=utf-8"
        self._send(200, file_path.read_bytes(), ctype)

    def do_POST(self) -> None:
        path = urlparse(self.path).path
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode("utf-8") if length else "{}"
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            self._json_response(400, {"error": "ongeldige JSON"})
            return

        if path == "/api/submit":
            self._submit_intake(data)
            return
        if path == "/api/accept-initiation":
            self._accept_initiation()
            return
        if path == "/api/reject-initiation":
            self._reject_initiation(data.get("note", ""))
            return
        self._json_response(404, {"error": "niet gevonden"})

    def _submit_intake(self, data: dict) -> None:
        submitted_at = datetime.now(timezone.utc).isoformat()
        project_slug = slugify(data.get("projectName", "project"))
        payload = {
            **data,
            "status": "submitted",
            "submittedAt": submitted_at,
            "projectSlug": project_slug,
        }
        write_json(SCRUM / "intake.json", payload)
        (DOCS / "businesscase.md").write_text(businesscase_md(data), encoding="utf-8")
        (SCRUM / "board.md").write_text(board_md(data), encoding="utf-8")
        peers = read_json(SCRUM / "peers.json", {"projectSlug": "", "peers": []})
        peers["projectSlug"] = project_slug
        peer_list = data.get("peers") or []
        if isinstance(peer_list, list):
            peers["peers"] = [
                {"slug": p.get("slug", ""), "outbox": p.get("outbox", "")}
                for p in peer_list
                if p.get("slug") and p.get("outbox")
            ]
        write_json(SCRUM / "peers.json", peers)
        outbox = read_json(
            SCRUM / "po-sync-out.json",
            {
                "projectSlug": "",
                "updatedAt": "",
                "sprintGoal": "",
                "readyStories": [],
                "provides": [],
                "dependsOn": [],
            },
        )
        outbox["projectSlug"] = project_slug
        outbox["updatedAt"] = submitted_at
        write_json(SCRUM / "po-sync-out.json", outbox)
        self._json_response(200, {"ok": True, "projectSlug": project_slug})

    def _accept_initiation(self) -> None:
        plan_path = SCRUM / "initiation-plan.json"
        plan = read_json(
            plan_path,
            {"status": "", "drawings": [], "adrs": [], "skills": {}, "epicOrder": []},
        )
        plan["status"] = "accepted"
        plan["note"] = ""
        plan["acceptedAt"] = datetime.now(timezone.utc).isoformat()
        write_json(plan_path, plan)
        self._set_adr_status("accepted")
        manifest = SCRUM / "skill-manifest.md"
        if manifest.is_file():
            text = manifest.read_text(encoding="utf-8")
            text = re.sub(r"^status:.*$", "status: accepted", text, count=1, flags=re.MULTILINE)
            manifest.write_text(text, encoding="utf-8")
        self._json_response(200, {"ok": True})

    def _reject_initiation(self, note: str) -> None:
        plan_path = SCRUM / "initiation-plan.json"
        plan = read_json(plan_path, {"status": "", "note": ""})
        plan["status"] = "proposed"
        plan["note"] = note.strip()
        write_json(plan_path, plan)
        self._set_adr_status("proposed")
        manifest = SCRUM / "skill-manifest.md"
        if manifest.is_file():
            text = manifest.read_text(encoding="utf-8")
            text = re.sub(r"^status:.*$", "status:", text, count=1, flags=re.MULTILINE)
            manifest.write_text(text, encoding="utf-8")
        self._json_response(200, {"ok": True})

    def _set_adr_status(self, status: str) -> None:
        adr_dir = DOCS / "adr"
        if not adr_dir.is_dir():
            return
        for path in adr_dir.glob("*.md"):
            if path.name in {"README.md", "0000-template.md"}:
                continue
            lines = []
            for line in path.read_text(encoding="utf-8").splitlines():
                if line.startswith("- Status:"):
                    lines.append(f"- Status: {status}")
                else:
                    lines.append(line)
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    if not STATIC.is_dir():
        raise SystemExit(f"Ontbrekende map: {STATIC}")
    print(f"Intake op http://{HOST}:{PORT} (map: {ROOT})")
    HTTPServer((HOST, PORT), Handler).serve_forever()


if __name__ == "__main__":
    main()