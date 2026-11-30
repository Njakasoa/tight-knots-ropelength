"""Replay the paper's certificates locally and record each command and its output."""

import argparse
import datetime
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Also replay the full test suite and historical experiments.")
    parser.add_argument("--check-only", action="store_true", help="Check the archived intervals without recomputing the default certificates.")
    parser.add_argument("--output-dir", type=Path, help="Create a fresh result directory at this path.")
    args = parser.parse_args()
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    out = (args.output_dir or ROOT / "results" / ("publication_reproduction_" + stamp)).resolve()
    out.mkdir(parents=True, exist_ok=False)
    commands = [["publication/checkers/check_endpoints.py"]]
    if not args.check_only:
        commands.extend([
            ["tests/test_equal_count_shells.py"],
            ["-m", "pytest", "-q", "tests/test_equal_pitch_finite.py", "tests/test_stadium_separation.py"],
            ["experiments/certify_circular_recovery.py"],
            ["experiments/certify_stadium_finite.py"],
            ["experiments/certify_stadium_recovery.py", "--output", str(out / "stadium_recovery.json")],
            ["experiments/certify_shell_bound.py", "--N", "512", "--M", "1024", "--output-dir", str(out / "shell_certificate")],
            ["publication/figures/make_figures.py", "--output-dir", str(out / "figures")],
            ["experiments/certify_nonuniform_correction.py"],
            ["experiments/certify_equal_count_threshold.py"],
            ["experiments/certify_planar_double.py"],
            ["experiments/certify_multiplicity.py"],
            ["experiments/certify_collective_gap.py"],
            ["experiments/certify_smooth_endpoints.py", "--output", str(out / "smooth_endpoints.json")],
        ])
    if args.full:
        commands.extend([
            ["-m", "pytest", "-q"],
            ["experiments/certify_block_boundary.py"],
            ["experiments/discover_block_sizes.py"],
            ["experiments/certify_refinement_topology.py", "results/variable_pitch_20260912T224501767133Z",
             "--verify", "results/topology_path_20260912T231158562188Z"],
        ])
    records = []
    for index, args_for_python in enumerate(commands):
        command = [sys.executable, *args_for_python]
        run = subprocess.run(command, cwd=ROOT, capture_output=True)
        (out / f"step_{index:02d}.log").write_bytes(run.stdout + b"\n" + run.stderr)
        records.append({"command": command, "returncode": run.returncode})
        if run.returncode:
            break

    sources = {"publication/main.tex", "publication/reproduce.py", "publication/PINNED_INPUTS.json"}
    sources.update(command[0] for command in commands if command[0].endswith(".py"))
    if not args.check_only:
        sources.update({"tests/test_equal_pitch_finite.py", "tests/test_stadium_separation.py",
                        "experiments/certify_equal_pitch.py", "experiments/certify_stadium.py",
                        "experiments/certify_circular_obstruction.py",
                        "experiments/certify_block_boundary.py",
                        "experiments/certify_block_partitions.py",
                        "experiments/certify_equal_count_threshold.py",
                        "experiments/certify_planar_double.py",
                        "experiments/certify_multiplicity.py",
                        "experiments/certify_collective_gap.py",
                        "experiments/certify_stadium_recovery.py",
                        "experiments/certify_smooth_endpoints.py"})
    record = {
        "commands": records,
        "success": all(step["returncode"] == 0 for step in records),
        "utc": stamp,
        "source_hashes": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in sorted(sources)},
    }
    (out / "reproduction.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(out)
    print("success", record["success"])
    return 0 if record["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
