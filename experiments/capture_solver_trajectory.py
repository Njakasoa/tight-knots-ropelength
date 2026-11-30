"""Capture 300 accepted Ridgerunner steps for one archived 12-component seed."""

import argparse
import gzip
import hashlib
import io
import json
import math
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "results" / "variable_pitch_20260912T224501767133Z"
UPSTREAM = "4ee3199e737dcd3580d8bfc5deb031cd53f5f554"
STEPS = 300
VERTICES = 576


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pack_trace(source, destination):
    """Check each event label and pack its exact binary64 values as NPY 1.0."""
    phases = [("input", -1), ("autoscaled", -1)]
    phases.extend((phase, i) for i in range(STEPS) for phase in ("pre", "post"))
    header = repr({"descr": "<f8", "fortran_order": False,
                   "shape": (len(phases), VERTICES, 3)})
    padding = (-(10 + len(header) + 1)) % 64
    header = (header + " " * padding + "\n").encode("ascii")
    with source.open("r", encoding="ascii") as trace, destination.open("xb") as target:
        with gzip.GzipFile(filename="", mode="wb", fileobj=target, mtime=0) as compressed:
            compressed.write(b"\x93NUMPY\x01\x00" + struct.pack("<H", len(header)) + header)
            for phase, index in phases:
                if trace.readline() != f"{phase} {index}\n":
                    raise ValueError(f"Missing or out-of-order event {phase} {index}")
                frame = io.BytesIO()
                for vertex in range(VERTICES):
                    coords = tuple(float.fromhex(s) for s in trace.readline().split())
                    if len(coords) != 3 or not all(map(math.isfinite, coords)):
                        raise ValueError(f"Invalid vertex {vertex} at {phase} {index}")
                    frame.write(struct.pack("<3d", *coords))
                compressed.write(frame.getvalue())
        if trace.readline() != f"done {STEPS}\n" or trace.read(1):
            raise ValueError("Missing or incorrect termination record")


def logged_steps(log):
    records = re.findall(r"^\s*(\d+) Rop:\s*(\S+) Str:\s*(\d+) MRstruts:\s*(\d+) Thi:\s*(\S+)",
                         log.read_text(encoding="ascii"), re.MULTILINE)
    if [int(record[0]) for record in records] != list(range(1, STEPS + 1)):
        raise ValueError(f"Incomplete solver progress in {log.name}")
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ridgerunner", type=Path, required=True,
                        help="Binary built from the pinned commit with ridgerunner-trace.patch")
    parser.add_argument("--seed", type=int, choices=(1729, 2718, 3141), required=True)
    parser.add_argument("--output-dir", type=Path, required=True, help="Fresh run directory")
    args = parser.parse_args()
    binary = args.ridgerunner.resolve(strict=True)
    out = args.output_dir.resolve()
    out.mkdir(parents=True, exist_ok=False)
    name = f"seed{args.seed}"
    initial = out / f"{name}.vect"
    shutil.copyfile(ARCHIVE / initial.name, initial)
    trace = out / "frames.hex"
    logfile = out / "run.log"
    flags = [initial.name, "-a", "-s", str(STEPS), "--StopTime=10",
             "--NoPNGOutput", "--NoOutputFiles", "--NoLsqrLog"]
    env = dict(os.environ, OPENBLAS_NUM_THREADS="1", RIDGERUNNER_TRACE=str(trace), LC_ALL="C")
    with logfile.open("wb") as handle:
        subprocess.run([str(binary), *flags], cwd=out, env=env, stdout=handle,
                       stderr=subprocess.STDOUT, check=True)
    steps = logged_steps(logfile)
    archived_steps = logged_steps(ARCHIVE / f"{name}.run.log")
    output = out / f"{name}.npy.gz"
    pack_trace(trace, output)
    final = Path(f"{name}.rr") / f"{name}.final.vect"
    terminal_bytes = (out / final).read_bytes().replace(b"\r\n", b"\n")
    initial_sha = hashlib.sha256(initial.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    report = {
        "seed": args.seed, "upstream_commit": UPSTREAM,
        "patch_sha256_lf": hashlib.sha256((ROOT / "scripts/software/ridgerunner-trace.patch")
                                         .read_bytes().replace(b"\r\n", b"\n")).hexdigest(),
        "executable_sha256": digest(binary), "solver_arguments": flags,
        "openblas_num_threads": 1, "input_sha256_lf": initial_sha,
        "raw_trace_sha256": digest(trace), "packed_trace_sha256": digest(output),
        "frames": 2 + 2 * STEPS, "vertices": VERTICES, "dtype": "<f8",
        "phase_order": ["input -1", "autoscaled -1", "pre i, post i for i = 0..299"],
        "stopping_step": int(steps[-1][0]),
        "final_vect_sha256_lf": hashlib.sha256(terminal_bytes).hexdigest(),
        "historical_final_vect_matches": terminal_bytes == (ARCHIVE / final).read_bytes().replace(b"\r\n", b"\n"),
        "matching_historical_progress_rows": sum(a == b for a, b in zip(steps, archived_steps)),
        "first_different_historical_row": next((int(a[0]) for a, b in zip(steps, archived_steps) if a != b), None),
    }
    (out / "capture.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
