# src/viz.py
"""
Minimal visualization helpers for EDA.
Use set_theme() once at the start of the notebook.
"""

import matplotlib.pyplot as plt
import seaborn as sns

def set_theme(style: str = "whitegrid", context: str = "notebook") -> None:
    """
    Set a consistent Seaborn/Matplotlib theme.
    Call once near the top of your notebook.
    """
    sns.set_theme(style=style, context=context, font_scale=1.1)
    plt.rcParams.update({
        "axes.spines.right": False,
        "axes.spines.top": False,
        "grid.alpha": 0.3
    })
