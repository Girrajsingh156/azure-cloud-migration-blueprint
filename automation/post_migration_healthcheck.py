#!/usr/bin/env python3
"""Post-migration HTTP/endpoint health validation and Markdown report generator."""

import argparse
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


def check_endpoint(url: str, timeout: int = 10) -> dict:
    """Probe an HTTP/HTTPS endpoint and measure status and latency."""
    start = time.perf_counter()
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            latency_ms = round((time.perf_counter() - start) * 1000, 2)
            return {
                "url": url,
                "status_code": resp.status,
                "latency_ms": latency_ms,
                "healthy": 200 <= resp.status < 400,
            }
    except (urllib.error.URLError, urllib.error.HTTPError) as exc:
        latency_ms = round((time.perf_counter() - start) * 1000, 2)
        return {
            "url": url,
            "status_code": getattr(exc, "code", 0),
            "latency_ms": latency_ms,
            "healthy": False,
        }


def render_markdown_report(results: list[dict]) -> str:
    """Format health results as a concise Markdown validation report."""
    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    lines = [
        "# Post-Migration Health Validation Report",
        f"- **Generated:** {timestamp}",
        "",
        "| Endpoint | HTTP Status | Latency (ms) | Result |",
        "| :--- | :---: | :---: | :---: |",
    ]
    for r in results:
        badge = "PASS" if r["healthy"] else "FAIL"
        lines.append(f"| {r['url']} | {r['status_code']} | {r['latency_ms']} | {badge} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate post-migration workload health.")
    parser.add_argument("--targets", nargs="+", required=True, help="Target URLs to verify")
    parser.add_argument("--output", type=Path, default=Path("post_migration_report.md"))
    args = parser.parse_args()

    results = [check_endpoint(url) for url in args.targets]
    report = render_markdown_report(results)
    args.output.write_text(report, encoding="utf-8")
    print(report)
    return 0 if all(r["healthy"] for r in results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
