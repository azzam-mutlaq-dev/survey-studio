"""
statistics.py
Computes descriptive statistics for a loaded dataset: mean, median, mode,
min, max, and standard deviation, for every numeric column, plus a helper
to render everything as a formatted summary string for the GUI / reports.
"""

import pandas as pd
import numpy as np


def compute_summary(df: pd.DataFrame) -> dict:
    """
    Compute descriptive statistics for every numeric column in df.

    Returns
    -------
    dict
        {column_name: {"mean": ..., "median": ..., "mode": ...,
                        "min": ..., "max": ..., "std": ...}}
    """
    if df is None or df.empty:
        return {}

    numeric_df = df.select_dtypes(include=[np.number])
    summary = {}

    for col in numeric_df.columns:
        series = numeric_df[col].dropna()
        if series.empty:
            continue

        mode_series = series.mode()
        mode_val = mode_series.iloc[0] if not mode_series.empty else float("nan")

        summary[col] = {
            "mean": round(float(series.mean()), 3),
            "median": round(float(series.median()), 3),
            "mode": round(float(mode_val), 3),
            "min": round(float(series.min()), 3),
            "max": round(float(series.max()), 3),
            "std": round(float(series.std(ddof=1)) if len(series) > 1 else 0.0, 3),
        }

    return summary


def compute_column_summary(df: pd.DataFrame, column: str) -> dict:
    """Compute stats for a single numeric column. Returns {} if invalid."""
    if df is None or column not in df.columns:
        return {}

    series = pd.to_numeric(df[column], errors="coerce").dropna()
    if series.empty:
        return {}

    mode_series = series.mode()
    mode_val = mode_series.iloc[0] if not mode_series.empty else float("nan")

    return {
        "mean": round(float(series.mean()), 3),
        "median": round(float(series.median()), 3),
        "mode": round(float(mode_val), 3),
        "min": round(float(series.min()), 3),
        "max": round(float(series.max()), 3),
        "std": round(float(series.std(ddof=1)) if len(series) > 1 else 0.0, 3),
    }


def format_summary_text(df: pd.DataFrame) -> str:
    """Render the full dataset summary as a human-readable string."""
    summary = compute_summary(df)
    if not summary:
        return "No numeric columns available to summarize."

    lines = []
    for col, stats in summary.items():
        lines.append(f"Column: {col}")
        lines.append(f"  Mean   : {stats['mean']}")
        lines.append(f"  Median : {stats['median']}")
        lines.append(f"  Mode   : {stats['mode']}")
        lines.append(f"  Min    : {stats['min']}")
        lines.append(f"  Max    : {stats['max']}")
        lines.append(f"  Std    : {stats['std']}")
        lines.append("")

    return "\n".join(lines)
