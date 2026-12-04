#!/usr/bin/env python3
"""Verify a context-enunciativo JSON report without interpreting its signals."""
from __future__ import annotations

import argparse
import json
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--path", required=True)
    args = parser.parse_args()
    path = Path(args.path)
    if not path.is_file():
        raise SystemExit(f"missing report: {path}")
    try:
        report = json.loads(path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SystemExit(f"invalid JSON report: {exc}") from exc
    required = {"version", "observaciones", "senales", "candados", "limites"}
    missing = sorted(required - report.keys())
    if missing:
        raise SystemExit(f"missing report fields: {', '.join(missing)}")
    if not isinstance(report["observaciones"], list) or not isinstance(report["senales"], list):
        raise SystemExit("observaciones and senales must be arrays")
    if report["candados"].get("can_decide_H") is not False:
        raise SystemExit("report must explicitly preserve can_decide_H=false")
    if report["candados"].get("modifica_input") is not False:
        raise SystemExit("report must explicitly preserve modifica_input=false")
    print(f"verified context report: {path} ({len(report['observaciones'])} observations, {len(report['senales'])} signals)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
