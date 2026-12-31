#!/usr/bin/env python3
"""Discover open-source developer/AI tools from GitHub repositories only.

Uses GitHub's repository search API. No third-party catalog or website is queried.
Search is necessarily bounded by GitHub's search limits; reruns update the index.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUERY_FILE = ROOT / "catalog" / "github-search-queries.txt"
OUTPUT_FILE = ROOT / "catalog" / "github-tools.json"
API = "https://api.github.com/search/repositories"
PER_PAGE = 100
MAX_PAGES = min(10, max(1, int(os.getenv("GITHUB_SEARCH_PAGES", "10"))))
TOP_REPOSITORIES = max(1, int(os.getenv("TOP_REPOSITORIES", "500")))


def load_queries() -> list[str]:
    return [
        line.strip()
        for line in QUERY_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]


def request_page(query: str, page: int, token: str) -> dict:
    params = urllib.parse.urlencode({"q": query, "sort": "stars", "order": "desc",
                                     "per_page": PER_PAGE, "page": page})
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "open-agent-forge-github-catalog",
        "Authorization": f"Bearer {token}",
    }
    req = urllib.request.Request(f"{API}?{params}", headers=headers)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429) and attempt < 3:
                reset = exc.headers.get("X-RateLimit-Reset")
                wait = max(2, min(60, int(reset) - int(time.time()))) if reset else 15 * (attempt + 1)
                time.sleep(wait)
                continue
            raise
    raise RuntimeError(f"GitHub search failed for {query!r}")


def normalize(repo: dict, query: str) -> dict:
    license_info = repo.get("license") or {}
    return {
        "id": repo["full_name"].lower(),
        "name": repo["name"],
        "full_name": repo["full_name"],
        "description": repo.get("description") or "",
        "github_url": repo["html_url"],
        "default_branch": repo.get("default_branch"),
        "language": repo.get("language"),
        "topics": sorted(repo.get("topics") or []),
        "stars": repo.get("stargazers_count", 0),
        "forks": repo.get("forks_count", 0),
        "open_issues": repo.get("open_issues_count", 0),
        "license_spdx": license_info.get("spdx_id") or "NOASSERTION",
        "license_name": license_info.get("name") or "Unknown",
        "archived": bool(repo.get("archived")),
        "disabled": bool(repo.get("disabled")),
        "created_at": repo.get("created_at"),
        "updated_at": repo.get("updated_at"),
        "pushed_at": repo.get("pushed_at"),
        "matched_query": query,
        "source": "GitHub repository search API",
        "integration_status": "discovered-not-verified",
    }


def main() -> int:
    token = os.getenv("GITHUB_TOKEN") or os.getenv("GH_TOKEN")
    if not token:
        print("GITHUB_TOKEN is required to run the catalog sync.", file=sys.stderr)
        return 2
    queries = load_queries()
    found: dict[str, dict] = {}
    errors: list[str] = []
    for index, query in enumerate(queries, 1):
        try:
            for page in range(1, MAX_PAGES + 1):
                payload = request_page(query, page, token)
                items = payload.get("items", [])
                for repo in items:
                    if repo.get("fork") or repo.get("private") or repo.get("disabled"):
                        continue
                    license_info = repo.get("license") or {}
                    spdx_id = license_info.get("spdx_id")
                    if not spdx_id or spdx_id == "NOASSERTION":
                        continue
                    record = normalize(repo, query)
                    previous = found.get(record["id"])
                    if previous:
                        previous["matched_queries"] = sorted(
                            set(previous.get("matched_queries", [previous["matched_query"]])) | {query}
                        )
                    else:
                        record["matched_queries"] = [query]
                        found[record["id"]] = record
                if len(items) < PER_PAGE or page * PER_PAGE >= min(payload.get("total_count", 0), 1000):
                    break
        except Exception as exc:
            errors.append(f"{query}: {type(exc).__name__}: {exc}")
        print(f"[{index}/{len(queries)}] {query} — {len(found)} unique repositories")
    records = sorted(found.values(), key=lambda item: (-item["stars"], item["full_name"].lower()))[:TOP_REPOSITORIES]
    result = {
        "schema_version": 1,
        "generated_at": dt.datetime.now(dt.timezone.utc).isoformat(),
        "source_policy": "GitHub repositories only; no external catalogs or websites",
        "query_count": len(queries),
        "repository_count": len(records),
        "selection": {"ranking": "stars-descending", "limit": TOP_REPOSITORIES,
                      "requires_github_detected_spdx_license": True},
        "search_limit_note": "GitHub search is capped at 1,000 results per query; this index is broad discovery, not a proof of exhaustiveness.",
        "errors": errors,
        "repositories": records,
    }
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(records)} GitHub repositories to {OUTPUT_FILE}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
