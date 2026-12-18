"""Geometry of a population of unit-normalized embedding vectors."""

import numpy as np


def unit(X):
    return X / np.maximum(np.linalg.norm(X, axis=-1, keepdims=True), 1e-12)


def metrics_at(X):
    N = len(X)
    m = X.mean(0); R = float(np.linalg.norm(m)); mh = m / max(R, 1e-12)
    p = X @ mh
    G = X @ X.T / N                                     # same nonzero spectrum as (1/N) X^T X
    lam, A = np.linalg.eigh(G)
    u = unit(X.T @ A[:, -1]); q = X @ u
    if q.mean() < 0:
        q = -q
    Xc = X - m
    lc = np.clip(np.linalg.eigvalsh(Xc @ Xc.T / N), 0, None)
    spread = 1 - R * R
    return {"n_active": N, "R": R, "spread_total": spread, "std_par_std": float(p.std()),
            "var_par_std": float(p.var()), "var_perp_std": spread - float(p.var()),
            "rms_q": float(np.sqrt(lam[-1])), "mean_q": float(q.mean()), "std_q": float(q.std()),
            "off_axis_q": 1 - float(lam[-1]), "eff_dim": float(lc.sum() ** 2 / max((lc ** 2).sum(), 1e-12))}
