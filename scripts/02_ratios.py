"""Level repulsion: Poisson vs GOE vs GUE gap ratios, and avoided crossings."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from random_matrices.ensembles import goe, gue, poisson
from random_matrices.spectra import gap_ratios, ratio_surmise

FIG_DIR = Path(__file__).resolve().parent.parent / "figures"

rng = np.random.default_rng(0)
N, M = 200, 500
ensembles = {
    "Poisson": (poisson, 0),
    "GOE": (lambda N, rng: np.linalg.eigvalsh(goe(N, rng)), 1),
    "GUE": (lambda N, rng: np.linalg.eigvalsh(gue(N, rng)), 2),
}
r_grid = np.linspace(0, 1, 400)

fig_ratios, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True)
for (name, (levels, beta)), ax in zip(ensembles.items(), axes):
    r = np.concatenate([gap_ratios(levels(N, rng)) for _ in range(M)])
    ax.hist(r, bins=50, range=(0, 1), density=True)
    ax.plot(r_grid, ratio_surmise(r_grid, beta))
    ax.set_title(name)
    ax.set_xlabel(r"$r$")
axes[0].set_ylabel(r"$P(r)$")
fig_ratios.savefig(FIG_DIR / "ratios.png", dpi=200, bbox_inches="tight")

rng = np.random.default_rng(0)
N = 8
ts = np.linspace(0, np.pi, 300)

A, B = goe(N, rng), goe(N, rng)
E_goe = np.array([np.linalg.eigvalsh(np.cos(t) * A + np.sin(t) * B) for t in ts])

A, B = np.diag(rng.standard_normal(N)), np.diag(rng.standard_normal(N))
E_diag = np.array([np.diag(np.cos(t) * A + np.sin(t) * B) for t in ts])

fig_crossings, axes = plt.subplots(1, 2, figsize=(12, 4), sharey=True)
axes[0].plot(ts, E_goe)
axes[0].set_title("GOE")
axes[1].plot(ts, E_diag)
axes[1].set_title("Diagonal")
for ax in axes:
    ax.set_xlabel(r"$t$")
axes[0].set_ylabel(r"$\lambda$")
fig_crossings.savefig(FIG_DIR / "crossings.png", dpi=200, bbox_inches="tight")
