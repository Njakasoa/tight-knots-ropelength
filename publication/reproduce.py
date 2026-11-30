"""Replay the paper's certificates locally and record each command and its output."""

import argparse
import datetime
import hashlib
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def checkout_state():
    # A source archive can replay the certificates without Git or a .git directory.
    try:
        def git(*arguments):
            return subprocess.check_output(
                ["git", *arguments], cwd=ROOT, text=True, stderr=subprocess.DEVNULL
            ).strip()

        return {"commit": git("rev-parse", "HEAD"), "dirty": bool(git("status", "--porcelain"))}
    except (OSError, subprocess.CalledProcessError):
        return {"commit": None, "dirty": None}


def file_sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true", help="Also replay the full test suite and historical experiments.")
    parser.add_argument("--check-only", action="store_true", help="Check the archived intervals without recomputing the default certificates.")
    parser.add_argument("--output-dir", type=Path, help="Create a fresh result directory at this path.")
    args = parser.parse_args()
    started = time.monotonic()
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    checkout = checkout_state()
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
            ["experiments/certify_block_boundary.py", "--output-dir", str(out / "block_boundary")],
            ["experiments/discover_block_sizes.py", "--output-dir", str(out / "block_search")],
            ["experiments/certify_refinement_topology.py", "results/variable_pitch_20260912T224501767133Z",
             "--verify", "results/topology_path_20260912T231158562188Z"],
        ])
        for seed in (1729, 2718, 3141):
            commands.append(["experiments/certify_trajectory_tubes.py",
                             f"results/ridgerunner_trajectories/seed{seed}", "--seed", str(seed)])
    sources = {"publication/main.tex", "publication/reproduce.py",
               "publication/PINNED_INPUTS.json", "publication/requirements-lock.txt"}
    sources.update(command[0] for command in commands if command[0].endswith(".py"))
    if args.full:
        sources.update({"scripts/software/ridgerunner-trace.patch", "experiments/capture_solver_trajectory.py",
                        "experiments/certify_solver_trajectory.py", "tests/test_solver_trajectory.py",
                        "tests/test_trajectory_tubes.py"})
        for seed in (1729, 2718, 3141):
            sources.add(f"results/ridgerunner_trajectories/seed{seed}/capture.json")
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
    source_hashes = {
        name: file_sha256(ROOT / name) if (ROOT / name).is_file() else None
        for name in sorted(sources)
    }
    records = []
    for index, args_for_python in enumerate(commands):
        command = [sys.executable, *args_for_python]
        step_utc = datetime.datetime.now(datetime.timezone.utc).isoformat()
        step_started = time.monotonic()
        run = subprocess.run(command, cwd=ROOT, capture_output=True)
        elapsed = time.monotonic() - step_started
        log = out / f"step_{index:02d}.log"
        log.write_bytes(run.stdout + b"\n" + run.stderr)
        records.append({"command": command, "returncode": run.returncode,
                        "started_utc": step_utc, "runtime_seconds": elapsed,
                        "log": log.name})
        if run.returncode:
            break

    record = {
        "experiment_id": "publication_reproduction_" + stamp,
        "git": checkout,
        "runtime": {"python": sys.version, "platform": platform.platform(),
                    "machine": platform.machine(), "processor": platform.processor(),
                    "logical_cpus": os.cpu_count()},
        "runtime_seconds": time.monotonic() - started,
        "commands": records,
        "success": all(step["returncode"] == 0 for step in records),
        "utc": stamp,
        "source_hashes": source_hashes,
        "outputs_sha256": {
            path.relative_to(out).as_posix(): file_sha256(path)
            for path in sorted(out.rglob("*")) if path.is_file()
        },
    }
    (out / "reproduction.json").write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    print(out)
    print("success", record["success"])
    return 0 if record["success"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
