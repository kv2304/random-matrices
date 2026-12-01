# Random matrix spectra
This samples GOE, GUE and ±1 Wigner matrices and follows how their eigenvalues fill Wigner's semicircle and repel each other. Their gap ratio statistics are checked against the GOE and GUE predictions and against uncorrelated (Poisson) levels.

## Physical motivation
Wigner replaced the unsolvable Hamiltonians of heavy nuclei with random symmetric matrices. Their level statistics appear in quantum systems with a chaotic classical counterpart (GOE with time-reversal symmetry, GUE without), while integrable systems follow Poisson statistics.

Problems such as chaotic quantum dots, disordered metals and interacting superconducting qubit arrays are described by these statistics.

## Results

### Semicircle law

<p align="center">
  <img src="figures/density.png" alt="Eigenvalue density against the semicircle" width="720">
</p>

GOE eigenvalue density against Wigner's semicircle. With 200,000 eigenvalues per $N$, the total variation distance falls from 0.72 % at $N = 50$ to 0.15 % at $N = 1000$.

### Avoided crossings

<p align="center">
  <img src="figures/crossings.png" alt="Avoided crossings of GOE levels and crossings of diagonal levels" width="720">
</p>

Eigenvalues of $H(t) = A\cos t + B\sin t$. Coupled GOE levels avoid each other and uncoupled diagonal levels cross.

### Gap ratios

<p align="center">
  <img src="figures/ratios.png" alt="Gap ratio distributions for Poisson, GOE and GUE" width="720">
</p>

Ratios of neighbouring level spacings against the surmise of Atas et al. (2013). The mean ratios match the large-$N$ values to within 0.1 %, and ±1 Wigner matrices match the GOE.

## Run

```
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python scripts/01_density.py
python scripts/02_ratios.py
```

The scripts write the figures to `figures/`, and the full analysis is in `notebooks/`.
