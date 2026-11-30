# Replaying the three recorded Ridgerunner trajectories

The capture records each accepted update of the 12-component, 576-vertex
experiment with starting seeds 1729, 2718 and 3141. At step 0 the first event
contains the doubles parsed from the input VECT. The second records the
initial autoscale. At each of 300 iterations the next pair records the state
after any thickness correction and the state after the accepted gradient
step. The resulting array has 602 frames. Each frame gives all 576 vertices
in component order. The input has 48 vertices in each closed component.

## Building the capture binary

Use a fresh checkout of the pinned Ridgerunner source. The patch uses zero
context against that revision. The laboratory checkout itself contains the
starting VECT files, patch and capture driver. From the lab root, set
`RR_SRC` to a new directory for the upstream checkout.

```sh
LAB=$(pwd)
git clone https://github.com/designbynumbers/ridgerunner.git "$RR_SRC"
git -C "$RR_SRC" checkout --detach 4ee3199e737dcd3580d8bfc5deb031cd53f5f554
git -C "$RR_SRC" apply --index --unidiff-zero "$LAB/scripts/software/ridgerunner-trace.patch"
```

With the upstream build dependencies available to the compiler and linker,
run the upstream `sh autogen.sh`, `./configure`, `make` and `make check` in
`$RR_SRC`. The November audit used the laboratory's local build layout. Given
a prepared build root `BUILD`, the patched source lives at
`$BUILD/vendor/ridgerunner`. The following reproduces its build and runtime
settings. The helper also runs the upstream tests and installs into the
build root. [Local build procedure](build_current.py) ·
[Dependency and source audit](../../ENVIRONMENT_AUDIT.md).

```sh
cd "$BUILD"
tc="$BUILD/vendor/toolchain/usr"
export OPENBLAS_CFLAGS="-I$tc/include/x86_64-linux-gnu/openblas-pthread"
export OPENBLAS_LIBS="-L$tc/lib/x86_64-linux-gnu/openblas-pthread -lopenblas"
python3 scripts/software/build_current.py ridgerunner
libs="$tc/lib/x86_64-linux-gnu"
export LD_LIBRARY_PATH="$libs/openblas-pthread:$libs:$BUILD/vendor/local-current/lib"
RR_BIN="$BUILD/vendor/ridgerunner/ridgerunner"
```

## Capturing and checking a run

Set `OUT` to a directory for results. Each seed's run directory must be
fresh. From the lab root run

```sh
cd "$LAB"
for seed in 1729 2718 3141; do
  python3 experiments/capture_solver_trajectory.py \
    --ridgerunner "$RR_BIN" --seed "$seed" --output-dir "$OUT/$seed"
done
```

The driver supplies the archived input, requests 300 steps with autoscaling,
uses one OpenBLAS thread, and disables PNG, animation files and LSQR logs.
Its ten-minute wall-clock ceiling leaves room for tracing. It requires a
termination record at exactly 300 steps. The September runs used a one-minute
ceiling and also reached 300.

Lossless hexadecimal floats come directly from the solver. The packer
checks every event label, iteration, vertex count and final record before
producing a little-endian binary64 NPY file with deterministic gzip headers.
It reports the input, binary, patch, raw trace and packed trace hashes in
`capture.json`. The 300 numbered status rows in `run.log` record ropelength,
strut and minimum-radius strut counts, and thickness at printed precision.
The packer compares those four fields, the step indices and the
line-ending-normalized final VECT against the historical files.
[Capture and packing code](../../experiments/capture_solver_trajectory.py).

The recorded solver mode has no symmetry, constraints, remeshing, Newton
correction, SONO or animation stepping. A thickness correction is a uniform
rescale. The steepest-descent search tries directions on copies, then accepts
one affine vertex step. The geometry checker uses the linear interpolation
between stored vertices for each transition. The full interval proof and
its scope are documented alongside the [trajectory checker](../../experiments/certify_solver_trajectory.py).

## Verification environment

The 30 November 2026 build used x86-64 Ubuntu 24.04.3 under WSL, GCC 13.3.0,
glibc 2.39, OpenBLAS pthread 0.3.26, LAPACKE 3.12.0, GSL 2.7.1 and
argtable2 2.13. The plCurve 10.1.0 source archive had SHA-256
`5aeca4ecc8784d5134618a14b700d3f62df7c8b9657b6bdb8e34fc1ebad7a6d8`.
The tsnnls 2.5.1 archive at commit `7cd10b01f7ba13d1fc2a46c68dec55103940db90`
had SHA-256 `49519e1c3cde1a04aa9077953d5bd2fef1b8bd7fff98d1e5fba7f941db459ed4`.
The resulting instrumented executable had SHA-256
`9d6d5c47e6e0067732209337205164a397555b94d37b00d851d5d1a0cdbdfc84`.
Ridgerunner passed all four upstream tests. The parallel solver runs took
40, 42 and 39 seconds respectively, in seed order.

In each run all 300 progress rows and the final VECT matched September.
A second set of runs, with fresh OS random seeds and the same binary,
reproduced the complete raw and packed trace hashes for all three searches.
The September archive retained its starting geometry, final geometry and
scalar logs. The intermediate coordinates certified here come from the
instrumented runs. [Historical inputs and logs](../../results/variable_pitch_20260912T224501767133Z).
