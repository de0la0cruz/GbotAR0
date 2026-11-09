#!/usr/bin/env python3
"""Run IR acceptance within the existing isolated no-network/no-live-write suite."""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().with_name("check-tower-hardening.py")), run_name="__main__")
