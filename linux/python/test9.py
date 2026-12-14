#!/usr/bin/env python3
"""Inspect a systemd unit without changing its state."""
import argparse
import subprocess

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("unit", help="systemd unit name, for example systemd-journald.service")
args = parser.parse_args()
result = subprocess.run(
    ["systemctl", "show", "--property=LoadState,ActiveState,SubState", "--", args.unit],
    check=False,
)
raise SystemExit(result.returncode)
