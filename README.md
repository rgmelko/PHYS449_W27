# 2D Ising Model Monte Carlo

A Python script that simulates the 2D Ising model with the Metropolis algorithm. It is the starting code for PHYS 449 (Machine Learning in Physics) at the University of Waterloo.

## Requirements

Python 3 with numpy and matplotlib.

<details>
<summary>New to installing Python packages?</summary>

1. Check that Python is installed. Try

   ```bash
   python3 --version
   ```

   or

   ```bash
   python --version
   ```

   If neither command is found, install Python from [python.org](https://www.python.org/downloads/).

2. Make a virtual environment in this folder and activate it:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

   On Windows, the second line is `.venv\Scripts\activate`.

3. Install the two packages:

   ```bash
   python -m pip install numpy matplotlib
   ```

Activate the virtual environment again whenever you open a new terminal:

```bash
source .venv/bin/activate
```

</details>

## Running it

```bash
python ising.py
```

This simulates a 16 × 16 lattice at 13 temperatures between 1.0 and 4.0 and takes about half a minute. To choose your own settings:

```bash
python ising.py --L 16 --sweeps 5000 --temperatures 1.0 2.7 4.0 --seed 1
```

Run `python ising.py --help` for the full list of options.

## Output

The script prints the mean energy per spin at each temperature and saves a plot of it to `energy_vs_temperature.png`.

## Using it in your own code

```python
from ising import run_mcmc

samples, energies = run_mcmc(L=16, n_samples=1000, temperature=2.7, seed=1)
```

`samples` and `energies` are NumPy arrays of shape `(n_samples, L, L)` and `(n_samples,)` respectively. `samples` has entries +1 and −1, and `energies` has the total energy of the corresponding configuration.

## Conventions

- Spins are +1 or −1 on an $L \times L$ square lattice with periodic boundaries.
- The energy is $H = -J \sum_{\langle i,j \rangle} s_i s_j$, summed over nearest-neighbour pairs, with $J = 1$.
- Temperature is in units of $J / k_B$. The critical temperature is $T_c \approx 2.269$.
- One sweep is $L^2$ attempted single-spin flips at randomly chosen sites.
