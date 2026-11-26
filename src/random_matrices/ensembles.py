"""Random matrix ensembles: GOE, GUE, Poisson baseline, non-Gaussian entries."""

import numpy as np


def goe(N, rng):
    """Sample an NxN real symmetric matrix from the Gaussian Orthogonal Ensemble (GOE)"""
    A = rng.standard_normal((N, N))
    H = (A + A.T) / np.sqrt(2 * N)
    return H


def gue(N, rng):
    """Sample an NxN complex Hermitian matrix from the Gaussian Unitary Ensemble (GUE)"""
    A = (rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))) / np.sqrt(2)
    H = (A + A.conj().T) / np.sqrt(2 * N)
    return H


def poisson(N, rng):
    """Sample N sorted uncorrelated levels as a no-repulsion (Poisson) baseline"""
    return np.sort(rng.uniform(0, 1, N))


def wigner(N, rng):
    """Sample an NxN real symmetric Wigner matrix with independent ±1 entries (non-Gaussian)"""
    A = rng.choice([-1.0, 1.0], size=(N, N))
    H = (np.triu(A) + np.triu(A, 1).T) / np.sqrt(N)
    return H


