#!/usr/bin/env python3
"""Enterprise workload discovery, 6Rs strategy classification, and migration wave planner."""

import argparse
import csv
import json
from collections import Counter
from pathlib import Path


def classify_6r(row: dict) -> str:
    """Assign a 6Rs migration strategy based on workload attributes."""
    os_type = row["os_type"].strip().lower()
    cloud_ready = row["cloud_ready"].strip().lower()
    eol_os = row["eol_os"].strip().lower()

    if eol_os == "yes" and cloud_ready == "no":
        return "Retire / Replace"
    if "sql" in os_type:
        return "Replatform (Azure SQL MI)"
    if cloud_ready == "yes" and os_type == "linux":
        return "Refactor / Replatform (App Service / AKS)"
    if cloud_ready == "partial":
        return "Rehost (Azure Migrate VM)"
    return "Rehost (Azure Migrate VM)"


def assign_wave(row: dict) -> str:
    """Map workload tier and dependency profile to a migration wave."""
    tier = row["tier"].strip().lower()
    if tier == "tier-3":
        return "Wave 1 (Pilot)"
    if tier == "tier-2":
        return "Wave 2 (Business Apps)"
    return "Wave 3 (Mission-Critical)"


def assess_inventory(csv_path: Path) -> dict:
    """Parse inventory CSV and generate structured migration assessment."""
    workloads = []
    with csv_path.open(newline="", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            strategy = classify_6r(row)
            wave = assign_wave(row)
            workloads.append(
                {
                    "app_id": row["app_id"],
                    "app_name": row["app_name"],
                    "tier": row["tier"],
                    "os_type": row["os_type"],
                    "cpu_cores": int(row["cpu_cores"]),
                    "memory_gb": int(row["memory_gb"]),
                    "storage_gb": int(row["storage_gb"]),
                    "recommended_6r": strategy,
                    "assigned_wave": wave,
                }
            )

    return {
        "total_workloads": len(workloads),
        "wave_summary": dict(Counter(w["assigned_wave"] for w in workloads)),
        "strategy_summary": dict(Counter(w["recommended_6r"] for w in workloads)),
        "workloads": workloads,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Assess workload inventory for Azure migration.")
    parser.add_argument("--input", required=True, type=Path, help="Input workload CSV path")
    parser.add_argument("--output", default=Path("migration_assessment_report.json"), type=Path)
    args = parser.parse_args()

    report = assess_inventory(args.input)
    args.output.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"Assessed {report['total_workloads']} workloads -> {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
