"""
Metropolis Monte Carlo for the 2D Ising model.
PHYS 449, University of Waterloo.

Spins are +1 or -1 on an L x L square lattice with periodic boundaries.
The energy is H = -J * (sum over nearest-neighbour pairs of s_i * s_j).
Temperature is measured in units of J / k_B.

Run it:
    python ising.py
    python ising.py --L 16 --sweeps 5000 --temperatures 1.0 2.7 4.0 --seed 1

Use it from your own code:
    from ising import run_mcmc
    samples, energies = run_mcmc(L=16, n_samples=1000, temperature=2.7)
"""

import argparse

import numpy as np

T_C = 2 / np.log(1 + np.sqrt(2))  # exact critical temperature, about 2.269


def init_spins(L, rng):
    """Random L x L configuration of +1 and -1 spins."""
    return rng.choice([-1, 1], size=(L, L))


def total_energy(spins, J=1.0):
    """Energy of a configuration. Each nearest-neighbour bond is counted once."""
    L = spins.shape[0]
    E = 0
    for i in range(L):
        for j in range(L):
            E += spins[i, j] * spins[i, (j + 1) % L]
            E += spins[i, j] * spins[(i + 1) % L, j]
    return -J * E


def energy_difference(spins, x, y, J=1.0):
    """Change in energy if the spin at (x, y) were flipped."""
    L = spins.shape[0]
    sum_neighbors = (
        spins[(x + 1) % L, y]
        + spins[(x - 1) % L, y]
        + spins[x, (y + 1) % L]
        + spins[x, (y - 1) % L]
    )
    return 2 * J * spins[x, y] * sum_neighbors


def metropolis_accept(dE, T, rng):
    """Accept a move that lowers the energy; otherwise accept with probability exp(-dE / T)."""
    if dE <= 0:
        return True
    return rng.random() < np.exp(-dE / T)


def run_mcmc(L, n_samples, temperature, J=1.0, seed=None):
    """
    Simulate an L x L Ising model at one temperature.

    One sample is recorded after every sweep. A sweep is L * L attempted
    single-spin flips at randomly chosen sites. The simulation starts from a
    random configuration.

    Returns
        samples:  array of shape (n_samples, L, L), entries +1 or -1
        energies: array of shape (n_samples,), the total energy of each sample
    """
    rng = np.random.default_rng(seed)
    spins = init_spins(L, rng)
    current_energy = total_energy(spins, J)

    samples = np.empty((n_samples, L, L), dtype=np.int8)
    energies = np.empty(n_samples)

    for n in range(n_samples):
        for _ in range(L * L):
            x, y = rng.integers(0, L, size=2)
            dE = energy_difference(spins, x, y, J)
            if metropolis_accept(dE, temperature, rng):
                spins[x, y] *= -1
                current_energy += dE
        samples[n] = spins
        energies[n] = current_energy

    return samples, energies


def main():
    parser = argparse.ArgumentParser(
        description="Mean energy per spin of the 2D Ising model as a function of temperature."
    )
    parser.add_argument("--L", type=int, default=16, help="lattice side length (default 16)")
    parser.add_argument("--sweeps", type=int, default=2000, help="sweeps per temperature (default 2000)")
    parser.add_argument(
        "--temperatures",
        type=float,
        nargs="+",
        default=list(np.arange(1.0, 4.01, 0.25)),
        help="temperatures to simulate (default 1.0 to 4.0 in steps of 0.25)",
    )
    parser.add_argument("--seed", type=int, default=None, help="random seed, for reproducible runs")
    parser.add_argument("--plot", default="energy_vs_temperature.png", help="file to save the plot to")
    parser.add_argument("--no-plot", action="store_true", help="print the table only")
    args = parser.parse_args()

    N = args.L * args.L
    print(f"2D Ising model, {args.L} x {args.L} lattice, {args.sweeps} sweeps per temperature")
    print(f"{'T':>6}  {'<E>/N':>8}")

    mean_energies = []
    for i, T in enumerate(args.temperatures):
        seed = None if args.seed is None else args.seed + i
        samples, energies = run_mcmc(args.L, args.sweeps, T, seed=seed)
        mean_energy = np.mean(energies) / N
        mean_energies.append(mean_energy)
        print(f"{T:6.3f}  {mean_energy:8.4f}", flush=True)

    if args.no_plot:
        return

    import matplotlib

    matplotlib.use("Agg")  # write the plot to a file without opening a window
    import matplotlib.pyplot as plt

    plt.figure(figsize=(7, 4.5))
    plt.plot(args.temperatures, mean_energies, "o-", color="red", markerfacecolor="black", label="Monte Carlo")
    plt.axvline(T_C, color="gray", linestyle="--", label=rf"$T_c \approx {T_C:.3f}$")
    plt.xlabel(r"$T$")
    plt.ylabel(r"$\langle E \rangle / N$")
    plt.title(rf"2D Ising model, ${args.L} \times {args.L}$")
    plt.legend()
    plt.tight_layout()
    plt.savefig(args.plot, dpi=150)
    print(f"Plot saved to {args.plot}")


if __name__ == "__main__":
    main()
