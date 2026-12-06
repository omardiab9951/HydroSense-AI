"""Small reusable utilities for reproducible Sprint 1 analysis."""

from __future__ import annotations

import random
import matplotlib.pyplot as plt
import numpy as np


def set_random_seeds(seed: int = 42) -> None:
    """Set Python and NumPy random seeds for repeatable notebook results."""
    random.seed(seed)
    np.random.seed(seed)


def set_plot_style() -> None:
    """Apply a clear, consistent Matplotlib style for notebook figures."""
    plt.style.use("seaborn-v0_8-whitegrid")
    plt.rcParams.update({"figure.figsize": (9, 5), "axes.titlesize": 13,
                         "axes.labelsize": 11, "figure.dpi": 100})


