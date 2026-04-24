"""PyRegHDFE — DEPRECATED. Use StatsPAI (``pip install statspai``).

``pyreghdfe`` is no longer maintained. v0.3.0 is the final release.
Its entire feature surface — multi-way FE OLS, robust / multi-way
cluster SEs, singleton dropping, weights, LSMR/LSQR Krylov solvers —
is now a strict subset of `StatsPAI <https://github.com/brycewang-stanford/StatsPAI>`_.

Migration guide:
https://github.com/brycewang-stanford/StatsPAI/blob/main/MIGRATION.md#migrating-from-pyreghdfe

This module still imports and works; it emits a ``DeprecationWarning``
and re-exports the legacy API so existing pipelines continue to run.
"""
from __future__ import annotations

import warnings

warnings.warn(
    "pyreghdfe is deprecated as of 0.3.0 and will receive no further "
    "updates. Migrate to StatsPAI: `pip install statspai` and use "
    "`import statspai as sp; sp.absorb_ols(...)`. See "
    "https://github.com/brycewang-stanford/StatsPAI/blob/main/MIGRATION.md"
    "#migrating-from-pyreghdfe",
    DeprecationWarning,
    stacklevel=2,
)

from .api import reghdfe
from .results import RegressionResults

__version__ = "0.3.0"
__all__ = ["reghdfe", "RegressionResults", "__version__"]
