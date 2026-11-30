# Free planar centers for the collar bound

[Theorem 021](THEOREM_021.md) proves the unrestricted law $I_n=2\pi+P_n$ whenever $n$ planar centers are pairwise at least two apart and their convex hull has perimeter at most $2\pi\sqrt{n+1}$. The centers can be placed anywhere. At 140 this freedom matters: the best single triangular lattice misses the budget by at least $0.00331893$.

## A rational certificate at 140

Take the 140 integer coordinate pairs in the [witness](../experiments/witnesses/collar_off_lattice/140.csv) and divide both coordinates by $10\,000$. Over all $\binom{140}{2}=9730$ pairs, the minimum squared distance is exactly

$$
                  \frac{400046810}{10^8}>4.
$$

The center hull has 22 vertices. Summing upward bounds on its Euclidean edge lengths gives perimeter at most $74.54983386$. The margin below $2\pi\sqrt{141}$ is at least $0.05885787$. Thus $I_{140}=2\pi+P_{140}$. This uses only an upper witness for the optimal planar perimeter.

## Verification and discovery

Run the following from the repository root. With an integer argument the verifier checks just that count; without arguments it checks every stored CSV.

~~~shell
python experiments/certify_collar_off_lattice.py 140
python experiments/certify_collar_off_lattice.py
~~~

The [verifier](../experiments/certify_collar_off_lattice.py) checks every pair with integers, builds the hull by signed integer cross products, and bounds each square root upwards using an integer square root. It compares the resulting sum with a downward-rounded value of the collar budget. The [independent check](../tests/test_collar_off_lattice.py) at 140 enumerates the supporting edges directly and recovers the same upper perimeter.

The search started at a packing in a circular container, removed the container constraint, and optimized the center-hull perimeter. Its linearized steps impose the supporting half-planes of the pair-distance constraints. A small dilation before rounding allows integer coordinates with a strict separation margin. Verification uses only the stored integers. [Sequential search](../experiments/search_collar_off_lattice.py) · [Packomania starting configuration at 140](https://www.packomania.com/cci/txt/cci140.txt).
