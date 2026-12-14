#!/usr/bin/env python3
"""Build workload dependency map and detect shared move-groups from inventory CSV."""

import argparse
import csv
from collections import defaultdict
from pathlib import Path


def build_dependency_graph(csv_path: Path) -> dict[str, list[str]]:
    """Construct adjacency list of application dependencies."""
    graph: dict[str, list[str]] = defaultdict(list)
    with csv_path.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            deps = [d.strip() for d in row.get("dependencies", "").split(";") if d.strip()]
            graph[row["app_id"]] = deps
    return dict(graph)


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze workload dependency chains.")
    parser.add_argument("--input", required=True, type=Path, help="Workload CSV path")
    args = parser.parse_args()

    graph = build_dependency_graph(args.input)
    print("=== Workload Dependency Matrix ===")
    for app_id, deps in graph.items():
        target = ", ".join(deps) if deps else "Standalone (No upstream deps)"
        print(f"  {app_id} --> {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
