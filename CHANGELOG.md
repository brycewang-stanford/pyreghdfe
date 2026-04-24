# Changelog

All notable changes to PyRegHDFE will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2026-04-24 — FINAL RELEASE — deprecated in favor of StatsPAI

### Deprecated

- **The entire `pyreghdfe` package is deprecated.** `import pyreghdfe`
  now emits a `DeprecationWarning`. Existing code continues to work
  (the API is unchanged), but no further updates, bug fixes, or
  feature development will happen in this repository. Trove classifier
  flipped to `Development Status :: 7 - Inactive`.

### Why

[StatsPAI](https://github.com/brycewang-stanford/StatsPAI)
(`pip install statspai`, v1.6.6+) ships the full `pyreghdfe` feature
surface — multi-way FE OLS, robust / multi-way cluster SE, singleton
drop, weights, LSMR/LSQR Krylov solvers — plus capabilities that
`pyreghdfe` never provided:

- PPML-HDFE (Poisson pseudo-ML with HDFE) via `sp.ppmlhdfe`.
- Formula interface: `sp.hdfe_ols("y ~ x | firm + year", data=df, cluster="firm")`.
- Rust-accelerated mean-sweep kernel.
- Unified result object with `.summary()`, `.to_latex()`, `.to_excel()`.

### Migration

```python
# pyreghdfe (legacy)
from pyreghdfe import reghdfe
res = reghdfe(data=df, y="wage", x=["experience"],
              fe=["firm_id", "year"], cluster=["firm_id"])

# StatsPAI equivalent
import statspai as sp
res = sp.absorb_ols(
    y=df["wage"].values,
    X=df[["experience"]].values,
    fe=df[["firm_id", "year"]],
    cluster=df["firm_id"].values,
    solver="lsmr",   # or "map" (faster default) / "lsqr"
)
```

Full migration guide:
<https://github.com/brycewang-stanford/StatsPAI/blob/main/MIGRATION.md#migrating-from-pyreghdfe>

### Where to file issues

This repository is archived. Open new issues against StatsPAI:
<https://github.com/brycewang-stanford/StatsPAI/issues>.

## [0.1.0] - 2025-01-25

### Added
- Initial release of PyRegHDFE
- Multi-dimensional fixed effects regression (up to 5+ dimensions)
- Multiple absorption algorithms:
  - Within transform for single fixed effects
  - Method of Alternating Projections (MAP) for multiple fixed effects
  - LSMR sparse solver for high-dimensional problems
- Robust standard errors (HC1)
- Cluster-robust standard errors (1-way and 2-way clustering)
- Weighted regression with analytic weights
- Comprehensive regression diagnostics:
  - R-squared (overall and within)
  - F-statistics
  - Confidence intervals
  - Standard errors, t-values, p-values
- Stata-like API and output formatting
- Automatic singleton dropping
- Full test suite with extensive coverage
- Complete documentation and examples

### Performance
- Efficient handling of large datasets (100K+ observations)
- Memory-optimized algorithms for high-dimensional fixed effects
- Comparable performance to Stata's reghdfe

### API
- `reghdfe()` main estimation function
- `RegressionResults` class with comprehensive output
- Type hints throughout the codebase
- Pandas-native interface

## Historical roadmap (superseded)

The roadmap items below were planned before `pyreghdfe` was deprecated.
They will **not** be implemented here. Equivalent or superior
functionality is available in
[StatsPAI](https://github.com/brycewang-stanford/StatsPAI); see its
changelog for the corresponding feature landings.

- Heterogeneous slopes / group-specific coefficients
- Parallel processing support
- Enhanced prediction functionality
- Additional robust standard error types (HC2, HC3)
- Group-level results (`group()` equivalent)
- Individual fixed effects control (`individual()` equivalent)
- Save fixed effects estimates (`savefe` equivalent)
- Full feature parity with Stata `reghdfe`
