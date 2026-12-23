#!/usr/bin/env python3
"""Bordadapter voor GitHub, GitLab en Taiga. Tokens alleen uit de omgeving."""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BOARD_MD = ROOT / "scrum" / "board.md"
LOCAL_PAGES = ROOT / "scrum" / "board-pages"


def repo_root() -> Path:
    return ROOT


def read_board_config() -> tuple[str, str]:
    tool, url = "", ""
    if not BOARD_MD.is_file():
        return tool, url
    for line in BOARD_MD.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line.startswith("tool:"):
            tool = line.split(":", 1)[1].strip().lower()
        elif line.startswith("url:"):
            url = line.split(":", 1)[1].strip()
    return tool, url


def http_json(
    method: str,
    url: str,
    headers: dict[str, str],
    body: dict | None = None,
) -> tuple[int, dict | list | str]:
    data = None
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers = {**headers, "Content-Type": "application/json"}
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            raw = resp.read().decode("utf-8")
            if not raw:
                return resp.status, {}
            try:
                return resp.status, json.loads(raw)
            except json.JSONDecodeError:
                return resp.status, raw
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            return exc.code, json.loads(raw)
        except json.JSONDecodeError:
            return exc.code, raw


@dataclass
class BoardAdapter(ABC):
    tool: str
    base_url: str

    @abstractmethod
    def ensure(self) -> None:
        ...

    @abstractmethod
    def list_items(self, kind: str) -> list[dict]:
        ...

    @abstractmethod
    def upsert(self, payload: dict) -> dict:
        ...

    @abstractmethod
    def comment(self, ref: str, text: str) -> dict:
        ...

    @abstractmethod
    def page(self, title: str, body: str) -> dict:
        ...


STATUS_LABELS = [
    ("New", "Nieuw"),
    ("Refining", "In verfijning"),
    ("Ready", "Gereed"),
    ("In sprint", "In sprint"),
    ("Done", "Klaar"),
    ("Blocked", "Geblokkeerd"),
]


class GitHubAdapter(BoardAdapter):
    def __init__(self, base_url: str) -> None:
        super().__init__("github", base_url)
        self.token = os.environ.get("GITHUB_TOKEN", "")
        m = re.match(r"https?://github\.com/([^/]+)/([^/]+)", base_url.rstrip("/"))
        if not m:
            raise SystemExit(f"GitHub-URL niet herkend: {base_url}")
        self.owner, self.repo = m.group(1), m.group(2).removesuffix(".git")

    def _headers(self) -> dict[str, str]:
        if not self.token:
            raise SystemExit("GITHUB_TOKEN ontbreekt in de omgeving.")
        return {
            "Authorization": f"Bearer {self.token}",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "User-Agent": "scrumteam-scaffold-board",
        }

    def _api(self, path: str, method: str = "GET", body: dict | None = None):
        url = f"https://api.github.com/repos/{self.owner}/{self.repo}{path}"
        return http_json(method, url, self._headers(), body)

    def ensure(self) -> None:
        code, data = self._api("")
        if code != 200:
            raise SystemExit(f"GitHub bereikbaarheid mislukt ({code}): {data}")
        print(f"GitHub-repository OK: {self.owner}/{self.repo}")
        for key, dutch in STATUS_LABELS:
            name = f"{dutch} ({key})"
            c, _ = self._api("/labels", "POST", {"name": name, "color": "ededed"})
            if c in (200, 201):
                print(f"Label aangemaakt: {name}")
            elif c == 422:
                print(f"Label bestaat al: {name}")
        epic_c, _ = self._api("/labels", "POST", {"name": "epic", "color": "5319e7"})
        if epic_c in (200, 201, 422):
            print("Label epic: OK")
        print("Maak handmatig een GitHub Project en koppel issues aan dit repository.")

    def list_items(self, kind: str) -> list[dict]:
        path = "/issues?state=all&per_page=30"
        if kind == "risk":
            path += "&labels=risk"
        code, data = self._api(path)
        if code != 200 or not isinstance(data, list):
            return []
        return [
            {
                "number": item.get("number"),
                "title": item.get("title"),
                "state": item.get("state"),
                "labels": [lb.get("name") for lb in item.get("labels", [])],
            }
            for item in data
        ]

    def upsert(self, payload: dict) -> dict:
        number = payload.get("number")
        title = payload.get("title", "Zonder titel")
        body = payload.get("body", "")
        labels = payload.get("labels", [])
        if number:
            code, data = self._api(f"/issues/{number}", "PATCH", {"title": title, "body": body, "labels": labels})
        else:
            code, data = self._api("/issues", "POST", {"title": title, "body": body, "labels": labels})
        if code not in (200, 201):
            raise SystemExit(f"Issue upsert mislukt ({code}): {data}")
        return data if isinstance(data, dict) else {"result": data}

    def comment(self, ref: str, text: str) -> dict:
        number = int(ref)
        code, data = self._api(f"/issues/{number}/comments", "POST", {"body": text})
        if code not in (200, 201):
            raise SystemExit(f"Commentaar mislukt ({code}): {data}")
        return data if isinstance(data, dict) else {"result": data}

    def page(self, title: str, body: str) -> dict:
        LOCAL_PAGES.mkdir(parents=True, exist_ok=True)
        safe = re.sub(r"[^\w\- ]", "", title).strip().replace(" ", "-")
        path = LOCAL_PAGES / f"github-{safe}.md"
        path.write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
        slug = title.replace(" ", "-")
        wiki_url = f"https://github.com/{self.owner}/{self.repo}/wiki/{urllib.parse.quote(slug)}"
        if not self.token:
            print(f"Lokaal opgeslagen: {path}. Zet wiki handmatig op: {wiki_url}")
            return {"local": str(path), "wiki": wiki_url}
        print(
            "GitHub-wiki via API vereist extra rechten. "
            f"Lokaal opgeslagen: {path}. Kopieer naar: {wiki_url}"
        )
        return {"local": str(path), "wiki": wiki_url}


class GitLabAdapter(BoardAdapter):
    def __init__(self, base_url: str) -> None:
        super().__init__("gitlab", base_url)
        self.token = os.environ.get("GITLAB_TOKEN", "")
        self.host = os.environ.get("GITLAB_HOST", "https://gitlab.com").rstrip("/")
        parsed = urllib.parse.urlparse(base_url)
        if parsed.netloc:
            self.host = f"{parsed.scheme}://{parsed.netloc}"
        path = parsed.path.strip("/")
        self.project_path = urllib.parse.unquote(path)

    def _headers(self) -> dict[str, str]:
        if not self.token:
            raise SystemExit("GITLAB_TOKEN ontbreekt in de omgeving.")
        return {"PRIVATE-TOKEN": self.token, "User-Agent": "scrumteam-scaffold-board"}

    def _enc_project(self) -> str:
        return urllib.parse.quote(self.project_path, safe="")

    def ensure(self) -> None:
        url = f"{self.host}/api/v4/projects/{self._enc_project()}"
        code, data = http_json("GET", url, self._headers())
        if code != 200:
            raise SystemExit(f"GitLab-project niet bereikbaar ({code}): {data}")
        print(f"GitLab-project OK: {self.project_path}")
        print("Gebruik het issuebord van dit project. Milestones zijn sprints.")

    def list_items(self, kind: str) -> list[dict]:
        url = f"{self.host}/api/v4/projects/{self._enc_project()}/issues?per_page=30"
        code, data = http_json("GET", url, self._headers())
        if code != 200 or not isinstance(data, list):
            return []
        return [{"iid": i.get("iid"), "title": i.get("title"), "state": i.get("state")} for i in data]

    def upsert(self, payload: dict) -> dict:
        iid = payload.get("iid")
        body = {
            "title": payload.get("title", "Zonder titel"),
            "description": payload.get("body", ""),
            "labels": ",".join(payload.get("labels", [])),
        }
        if iid:
            url = f"{self.host}/api/v4/projects/{self._enc_project()}/issues/{iid}"
            code, data = http_json("PUT", url, self._headers(), body)
        else:
            url = f"{self.host}/api/v4/projects/{self._enc_project()}/issues"
            code, data = http_json("POST", url, self._headers(), body)
        if code not in (200, 201):
            raise SystemExit(f"GitLab issue mislukt ({code}): {data}")
        return data if isinstance(data, dict) else {"result": data}

    def comment(self, ref: str, text: str) -> dict:
        iid = int(ref)
        url = f"{self.host}/api/v4/projects/{self._enc_project()}/issues/{iid}/notes"
        code, data = http_json("POST", url, self._headers(), {"body": text})
        if code not in (200, 201):
            raise SystemExit(f"GitLab notitie mislukt ({code}): {data}")
        return data if isinstance(data, dict) else {"result": data}

    def page(self, title: str, body: str) -> dict:
        LOCAL_PAGES.mkdir(parents=True, exist_ok=True)
        safe = re.sub(r"[^\w\- ]", "", title).strip().replace(" ", "-")
        path = LOCAL_PAGES / f"gitlab-{safe}.md"
        path.write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
        print(f"Wiki-pagina lokaal: {path}. Publiceer in de projectwiki van GitLab.")
        return {"local": str(path)}


class TaigaAdapter(BoardAdapter):
    def __init__(self, base_url: str) -> None:
        super().__init__("taiga", base_url)
        self.token = os.environ.get("TAIGA_TOKEN", "")
        self.taiga_url = os.environ.get("TAIGA_URL", base_url or "").rstrip("/")
        self.project_slug = os.environ.get("TAIGA_PROJECT", "")

    def _headers(self) -> dict[str, str]:
        if not self.token:
            raise SystemExit("TAIGA_TOKEN ontbreekt in de omgeving.")
        return {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
            "User-Agent": "scrumteam-scaffold-board",
        }

    def ensure(self) -> None:
        if not self.taiga_url:
            raise SystemExit("TAIGA_URL ontbreekt.")
        code, data = http_json("GET", f"{self.taiga_url}/api/v1/projects", self._headers())
        if code != 200:
            raise SystemExit(f"Taiga niet bereikbaar ({code}): {data}")
        print("Taiga bereikbaar. Zet TAIGA_PROJECT op de projectslug.")
        if self.project_slug:
            print(f"Projectslug: {self.project_slug}")

    def list_items(self, kind: str) -> list[dict]:
        return []

    def upsert(self, payload: dict) -> dict:
        print("Taiga-upsert: stub. Gebruik de REST-API met TAIGA_PROJECT ingesteld.")
        return {"stub": True, "payload": payload}

    def comment(self, ref: str, text: str) -> dict:
        print(f"Taiga-commentaar stub op {ref}: {text[:80]}...")
        return {"stub": True}

    def page(self, title: str, body: str) -> dict:
        LOCAL_PAGES.mkdir(parents=True, exist_ok=True)
        safe = re.sub(r"[^\w\- ]", "", title).strip().replace(" ", "-")
        path = LOCAL_PAGES / f"taiga-{safe}.md"
        path.write_text(f"# {title}\n\n{body}\n", encoding="utf-8")
        return {"local": str(path)}


def adapter_for(tool: str, url: str) -> BoardAdapter:
    if tool == "github":
        return GitHubAdapter(url)
    if tool == "gitlab":
        return GitLabAdapter(url)
    if tool == "taiga":
        return TaigaAdapter(url)
    raise SystemExit(f"Onbekend bordhulpmiddel: {tool!r}. Kies github, gitlab of taiga in scrum/board.md.")


def main() -> None:
    if len(sys.argv) < 2:
        print("Gebruik: board.py ensure|list|upsert|comment|page [json-of-tekst]")
        raise SystemExit(2)
    cmd = sys.argv[1].lower()
    tool, url = read_board_config()
    if not tool or not url:
        if cmd == "ensure":
            LOCAL_PAGES.mkdir(parents=True, exist_ok=True)
            print("scrum/board.md heeft nog geen tool en url. Vul die in via de intake.")
            return
        raise SystemExit("scrum/board.md mist tool of url.")
    board = adapter_for(tool, url)
    if cmd == "ensure":
        board.ensure()
        return
    if cmd == "list":
        kind = sys.argv[2] if len(sys.argv) > 2 else "story"
        print(json.dumps(board.list_items(kind), indent=2, ensure_ascii=False))
        return
    if cmd == "upsert":
        payload = json.loads(sys.stdin.read() or "{}")
        print(json.dumps(board.upsert(payload), indent=2, ensure_ascii=False))
        return
    if cmd == "comment":
        if len(sys.argv) < 4:
            raise SystemExit("comment <ref> <tekst>")
        print(json.dumps(board.comment(sys.argv[2], sys.argv[3]), indent=2, ensure_ascii=False))
        return
    if cmd == "page":
        if len(sys.argv) < 4:
            raise SystemExit("page <titel> <bestand-pad>")
        body = Path(sys.argv[3]).read_text(encoding="utf-8")
        print(json.dumps(board.page(sys.argv[2], body), indent=2, ensure_ascii=False))
        return
    raise SystemExit(f"Onbekend commando: {cmd}")


if __name__ == "__main__":
    main()