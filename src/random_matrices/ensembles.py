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


