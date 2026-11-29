"""Spectral statistics and reference curves: gap ratios, semicircle, ratio surmise."""

import numpy as np


def semicircle(lmbda):
    """Wigner semicircle density on [-2, 2], zero outside"""
    lmbda = np.clip(lmbda, -2, 2)
    return np.sqrt(4 - lmbda**2) / (2 * np.pi)


def semicircle_cdf(lmbda):
    """Cumulative distribution of the Wigner semicircle, 0 below -2 and 1 above 2"""
    lmbda = np.clip(lmbda, -2, 2)
    return 0.5 + lmbda * np.sqrt(4 - lmbda**2) / (4 * np.pi) + np.arcsin(lmbda / 2) / np.pi


def gap_ratios(lmbda):
    """Ratios min/max of consecutive level spacings from a sorted spectrum"""
    s = np.diff(lmbda)
    return np.minimum(s[:-1], s[1:]) / np.maximum(s[:-1], s[1:])


def ratio_surmise(r, beta):
    """Surmise for the gap ratio density on [0, 1], beta = 0 (Poisson), 1 (GOE) or 2 (GUE)"""
    if beta == 0:
        return 2 / (1 + r)**2
    Z = {1: 8 / 27, 2: 4 * np.pi / (81 * np.sqrt(3))}[beta]
    return 2 / Z * (r + r**2)**beta / (1 + r + r**2)**(1 + 3 * beta / 2)

