"""Semicircle density emerging with N."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from random_matrices.ensembles import goe
from random_matrices.spectra import semicircle

FIG_PATH = Path(__file__).resolve().parent.parent / "figures" / "density.png"

lmbda_grid = np.linspace(-2, 2, 400)
rho = semicircle(lmbda_grid)

rng = np.random.default_rng(0)
Ns = [50, 200, 1000]

fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)
for N, ax in zip(Ns, axes):
    M = 20000 // N
    lmbda = np.concatenate([np.linalg.eigvalsh(goe(N, rng)) for _ in range(M)])
    ax.hist(lmbda, bins=50, density=True)
    ax.plot(lmbda_grid, rho)
    ax.set_title(f"N = {N}")
    ax.set_xlabel(r"$\lambda$")
axes[0].set_ylabel(r"$\rho(\lambda)$")

plt.savefig(FIG_PATH, dpi=200, bbox_inches="tight")
