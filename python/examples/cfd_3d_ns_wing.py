#!/usr/bin/env python3
"""Example: cfd_3d_ns_wing — HENFLOW SDK 0.1.2."""
"""
Problem
    Demonstrate `cfd_3d_ns_wing` for early screening workflows.

Inputs / units
    Geometry and flight parameters use SI unless noted (m, m/s, Pa, kg).

Run steps
    1. Load API key from environment (offline tests mock the HTTP layer).
    2. Build the request body in `main()`.
    3. Invoke the verified SDK entry point for `cfd_3d_ns_wing`.
    4. Write JSON/CSV under `results/` and inspect Trust / HOLD.

Interpret results
    Read `summary`, force/mesh metrics, and any `holdCodes` before decisions.

Assumptions
    Screening defaults; not certification analysis.

Trust / HOLD
    Use `trust_summary` (HENFOIL) or payload `decisionGate` / `holdCodes`; treat HOLD as block.
"""
import json
import os
from pathlib import Path

from henflow import Client

RESULTS = Path(__file__).resolve().parents[2] / "results"
RESULTS.mkdir(parents=True, exist_ok=True)


def main() -> dict:
    api_key = os.environ.get("HENFLOW_API_KEY", "offline-mock-key")
    client = Client(api_key=api_key)
    proj = client.create_project({'name': 'cfd-screen', 'tags': ['examples']})
    pid = proj.get('id') or proj.get('projectId') or 'demo-project'
    out = client.cfd_3d_ns_wing({'projectId': pid, 're': 3e6, 'mach': 0.15, 'alpha_deg': 4}, await_job=False)
    (RESULTS / "cfd_3d_ns_wing.json").write_text(json.dumps(out, indent=2, default=str))
    return out


if __name__ == "__main__":
    main()
