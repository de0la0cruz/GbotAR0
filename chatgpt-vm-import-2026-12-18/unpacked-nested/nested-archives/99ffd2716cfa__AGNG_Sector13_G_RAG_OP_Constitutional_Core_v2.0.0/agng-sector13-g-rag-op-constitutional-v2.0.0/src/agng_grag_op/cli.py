"""gragctl: the only supported Sector 13 control surface."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import PROTOCOL


def command_doctor(args) -> int:
    from .doctor import run_doctor

    report = run_doctor(args.config)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["status"] == "PASS" else 2


def command_schema(args) -> int:
    from .contracts import sha256_file

    print(
        json.dumps(
            {
                "protocol": PROTOCOL,
                "schema": str(args.schema.resolve()),
                "schema_digest": sha256_file(args.schema),
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


def command_run(args) -> int:
    from .runtime import build_runtime

    runtime, request = build_runtime(args.config, args.request)
    graph = runtime.orchestration_graph
    result = graph.invoke(
        {"request": request, "runtime": runtime.gateway, "stage": "NEW"},
        {"configurable": {"thread_id": request["run_id"]}},
    )
    print(json.dumps(result, indent=2, sort_keys=True, default=str))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="gragctl")
    parser.add_argument("--config", type=Path, required=True)
    subparsers = parser.add_subparsers(dest="command", required=True)

    doctor = subparsers.add_parser("doctor")
    doctor.set_defaults(function=command_doctor)

    schema = subparsers.add_parser("schema-digest")
    schema.add_argument("--schema", type=Path, required=True)
    schema.set_defaults(function=command_schema)

    run = subparsers.add_parser("run")
    run.add_argument("--request", type=Path, required=True)
    run.set_defaults(function=command_run)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    return args.function(args)


if __name__ == "__main__":
    raise SystemExit(main())
