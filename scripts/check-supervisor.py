#!/usr/bin/env python3
"""Run the existing no-process/no-network suite with staged supervisor coverage."""
import argparse
import os
import runpy
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("--stage", type=int, choices=range(1, 8), required=True)
args = parser.parse_args()
os.environ["GBOTAR0_SUPERVISOR_TEST_STAGE"] = str(args.stage)
runpy.run_path(str(Path(__file__).with_name("check-tower-hardening.py")), run_name="__main__")
