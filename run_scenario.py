#!/usr/bin/env python3
"""Run the Munich scenario and record the standard outputs.

Writes to the output folder (default: output/):
    edgedata_15min.xml   vehicles entering each edge, mean speed etc. per 15-minute interval
    summary.xml          network-wide state per simulation step
    tripinfo.xml         one record per finished trip
    statistics.xml       run totals (inserted, teleports, mean travel time, ...)

Examples:
    python run_scenario.py                    # full run, 05:50-12:00
    python run_scenario.py --end 22800        # first 30 simulated minutes
    python run_scenario.py --gui              # same outputs, with sumo-gui
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "munich_scenario.sumocfg"
BASE_ADDITIONALS = ["demand/vehicle_types.add.xml", "network/munich_scenario.poly.xml"]
INTERVAL_S = 900
BEGIN_S = 21000

EDGEDATA_TEMPLATE = """<additional>
    <edgeData id="flows_15min" period="{period}" begin="{begin}" file="{file}" excludeEmpty="true"/>
</additional>
"""


def find_sumo_binary(gui: bool) -> str:
    """Return the path of sumo or sumo-gui, from PATH or SUMO_HOME."""
    name = "sumo-gui" if gui else "sumo"
    found = shutil.which(name)
    if found:
        return found
    sumo_home = os.environ.get("SUMO_HOME")
    if sumo_home:
        candidate = Path(sumo_home) / "bin" / name
        if candidate.is_file():
            return str(candidate)
    raise FileNotFoundError(
        f"'{name}' not found on PATH or in $SUMO_HOME/bin. "
        "Install SUMO, e.g. with: pip install eclipse-sumo==1.26.0"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--output-dir", type=Path, default=ROOT / "output", help="folder for output files")
    parser.add_argument("--end", type=int, help="end time in seconds since midnight (default: from config, 43200)")
    parser.add_argument("--seed", type=int, help="random seed (default: from config, 42)")
    parser.add_argument("--gui", action="store_true", help="run with sumo-gui")
    args, extra = parser.parse_known_args()

    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)

    edgedata_add = out / "edgedata.add.xml"
    edgedata_add.write_text(
        EDGEDATA_TEMPLATE.format(period=INTERVAL_S, begin=BEGIN_S, file=out / "edgedata_15min.xml")
    )

    additionals = [str(ROOT / p) for p in BASE_ADDITIONALS] + [str(edgedata_add)]
    cmd = [
        find_sumo_binary(args.gui),
        "-c", str(CONFIG),
        "--additional-files", ",".join(additionals),
        "--summary-output", str(out / "summary.xml"),
        "--tripinfo-output", str(out / "tripinfo.xml"),
        "--statistic-output", str(out / "statistics.xml"),
    ]
    if args.end is not None:
        cmd += ["--end", str(args.end)]
    if args.seed is not None:
        cmd += ["--seed", str(args.seed)]
    cmd += extra  # any further SUMO options are passed through unchanged

    print("Running:", " ".join(cmd), flush=True)
    result = subprocess.run(cmd, cwd=ROOT)
    if result.returncode != 0:
        print(f"SUMO exited with code {result.returncode}", file=sys.stderr)
        return result.returncode
    print(f"Outputs written to {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
