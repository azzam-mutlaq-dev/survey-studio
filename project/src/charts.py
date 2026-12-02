"""Matplotlib chart factory used by the Qt UI and export services."""
import re
import matplotlib
matplotlib.use("Agg")
from matplotlib.figure import Figure
import pandas as pd
from src.processing import aggregate

COLORS = ["#8B5CF6", "#38BDF8", "#34D399", "#FBBF24", "#F87171", "#A78BFA", "#22D3EE", "#FB7185", "#4ADE80", "#60A5FA", "#C084FC", "#FDBA74"]


_ISO_TEMPORAL = re.compile(r"^\d{4}-\d{2}(?:-\d{2})?(?:[ T].*)?$")


def _line_category_order(frame, column, grouped):
    """Keep category order for lines, sorting unambiguous ISO dates chronologically."""
    keys = frame[column].astype("string")
    missing_label = None
    if keys.isna().any():
        observed = set(keys.dropna().tolist())
        missing_label = "(Missing)"
        suffix = 2
        while missing_label in observed:
            missing_label = f"(Missing) #{suffix}"
            suffix += 1
        keys = keys.fillna(missing_label)

    order = [value for value in pd.unique(keys) if value in grouped.index]
    date_values = [value for value in order if value != missing_label]
    is_iso_temporal = bool(date_values) and all(
        _ISO_TEMPORAL.fullmatch(str(value)) for value in date_values
    )
    if is_iso_temporal:
        parsed = pd.to_datetime(pd.Series(date_values), format="mixed", errors="coerce", utc=True)
        if parsed.notna().all():
            date_values = [value for _, value in sorted(zip(parsed.tolist(), date_values))]
            order = date_values + ([missing_label] if missing_label in grouped.index else [])
    return order


def _visual_text(value):
    """Return logical Unicode text; Matplotlib's text renderer shapes Arabic.

    Reversing the string with python-bidi here is counterproductive: current
    Matplotlib backends already shape and lay out Arabic, so bidi-reordering it
    a second time makes words read backwards. Keeping logical order also avoids
    corrupting mixed Arabic/Latin labels and column names.
    """
    return str(value)


def chart_figure(frame, x, y, operation="Count", kind="bar", accent=COLORS[0], theme="dark", title=None, language="en"):
    """Build a labeled bar, pie, or donut figure from grouped survey data."""
    if kind not in {"bar", "pie", "donut", "line", "histogram", "scatter"}:
        raise ValueError(f"Unsupported chart type: {kind}")
    if kind in {"histogram", "scatter"}:
        data = None
    else:
        grouped = aggregate(frame, x, y, operation)
        data = (grouped.reindex(_line_category_order(frame, x, grouped))
                if kind == "line" else grouped.head(12))
    if data is not None and data.empty: raise ValueError("No usable data for the selected chart.")
    dark = theme == "dark"
    # Match the chart well to the Flutter-inspired layered card surfaces, so
    # the plotting area reads as a deliberate inset instead of a black slab.
    bg, fg, grid = ("#191822", "#F5F5F7", "#3B3948") if dark else ("#F8F6FC", "#18181B", "#DDD8E7")
    fig = Figure(figsize=(8.2, 5.0), dpi=120, facecolor=bg)
    ax = fig.add_subplot(111, facecolor=bg)
    labels = [_visual_text(label) for label in data.index] if data is not None else []
    op_label = {"Count":"عدد الإجابات", "Sum":"المجموع", "Mean":"المتوسط"}.get(operation, operation) if language == "ar" else operation
    # Keep source labels intact for composed titles. Shaping a label and then
    # shaping the composed title again corrupts Arabic presentation forms.
    x_raw, y_raw = str(x), str(y)
    x_label, y_label = _visual_text(x_raw), _visual_text(y_raw)
    if kind == "bar":
        colors = [accent] + COLORS[1:]
        bars = ax.bar(range(len(data)), data.values, color=colors, width=.68, zorder=3)
        ax.set_xticks(range(len(data)), labels, rotation=25, ha="right")
        ax.set_xlabel(x_label)
        # Rotated Arabic labels are spaced unnaturally by Matplotlib's text
        # layout. The title and chart context already name this measure.
        ax.set_ylabel(_visual_text(op_label) if language != "ar" else "")
        ax.grid(axis="y", color=grid, alpha=.42, linewidth=.7, zorder=0)
        ax.bar_label(bars, fmt="%.3g", padding=4, color=fg, fontsize=9)
    elif kind == "line":
        ax.plot(range(len(data)), data.values, color=accent, marker="o", linewidth=2.4, markersize=6)
        ax.fill_between(range(len(data)), data.values, color=accent, alpha=.12)
        tick_positions = list(range(0, len(data), max(1, (len(data) + 11) // 12)))
        if tick_positions and tick_positions[-1] != len(data) - 1:
            tick_positions.append(len(data) - 1)
        ax.set_xticks(tick_positions, [labels[i] for i in tick_positions], rotation=25, ha="right")
        ax.set_xlabel(x_label)
        ax.set_ylabel(_visual_text(op_label) if language != "ar" else ""); ax.grid(axis="y", color=grid, alpha=.42, linewidth=.7)
    elif kind == "histogram":
        values = pd.to_numeric(frame[y], errors="coerce").replace([float("inf"), float("-inf")], pd.NA).dropna()
        if values.empty: raise ValueError(f"The selected Y column '{y}' has no numeric values for a histogram.")
        ax.hist(values, bins=min(24, max(5, int(len(values) ** .5))), color=accent, edgecolor=bg, alpha=.9)
        ax.set_xlabel(y_label); ax.set_ylabel("Frequency" if language == "en" else ""); ax.grid(axis="y", color=grid, alpha=.35)
    elif kind == "scatter":
        x_numeric = pd.to_numeric(frame[x], errors="coerce")
        y_numeric = pd.to_numeric(frame[y], errors="coerce").replace([float("inf"), float("-inf")], pd.NA)
        non_missing_x = frame[x].dropna()
        x_is_numeric = not non_missing_x.empty and x_numeric.loc[non_missing_x.index].notna().all()
        if x_is_numeric:
            points = pd.DataFrame({"x": x_numeric, "y": y_numeric}).dropna()
            if points.empty:
                raise ValueError("Scatter charts need at least one valid numeric X/Y pair.")
            ax.scatter(points.x, points.y, s=46, color=accent, alpha=.78, edgecolors=bg, linewidths=.5)
        elif y_numeric.notna().any():
            # Survey datasets commonly pair one numeric score with a category.
            # Plot categories as ordered strips instead of rejecting the chart.
            categories = frame[x].astype("string").fillna("(Missing)")
            category_order = list(pd.unique(categories))
            codes = pd.Categorical(categories, categories=category_order).codes.astype(float)
            valid = y_numeric.notna().to_numpy()
            codes = codes[valid]
            values = y_numeric.to_numpy()[valid]
            jitter = ((pd.Series(range(len(codes))).to_numpy() % 7) - 3) * .035
            ax.scatter(codes + jitter, values, s=46, color=accent, alpha=.78, edgecolors=bg, linewidths=.5)
            ax.set_xticks(range(len(category_order)), [_visual_text(c) for c in category_order], rotation=20, ha="right")
        else:
            message = (
                "Scatter charts need a numeric Y column; choose a numeric score or measure."
                if language == "en" else
                "يتطلب المخطط المبعثر عمود Y رقمياً؛ اختر عمود درجات أو قياس رقمي."
            )
            raise ValueError(message)
        ax.set_xlabel(x_label); ax.set_ylabel(y_label if language != "ar" else ""); ax.grid(color=grid, alpha=.35)
    else:
        if (data < 0).any():
            message = (
                "Pie and donut charts require non-negative values. Choose Count or use a bar chart."
                if language == "en" else
                "يتطلب المخطط الدائري والحلقي قيماً غير سالبة. اختر العدّ أو استخدم مخطط الأعمدة."
            )
            raise ValueError(message)
        if float(data.sum()) <= 0:
            message = (
                "Pie and donut charts need at least one value greater than zero."
                if language == "en" else
                "يتطلب المخطط الدائري والحلقي وجود قيمة واحدة على الأقل أكبر من صفر."
            )
            raise ValueError(message)
        colors = [accent] + COLORS[1:]
        total = float(data.sum())
        wedges, texts, values = ax.pie(data.values, labels=labels, colors=colors,
            autopct=lambda pct: f"{total * pct / 100:,.3g}\n{pct:.1f}%", startangle=90,
            wedgeprops={"linewidth": 2, "edgecolor": bg},
            textprops={"color": fg, "fontsize": 9})
        for text in values:
            text.set_fontweight("bold")
        if kind == "donut":
            centre = matplotlib.patches.Circle((0, 0), .56, fc=bg)
            ax.add_artist(centre)
            ax.text(0, 0, f"{data.sum():,.3g}", ha="center", va="center", color=fg, fontsize=14, fontweight="bold")
    chart_title = title or (f"{y_raw} حسب {x_raw} · {op_label}" if language == "ar" else f"{y_raw} by {x_raw} · {op_label}")
    ax.set_title(_visual_text(chart_title), color=fg, fontsize=14, pad=16,
                 loc="right" if language == "ar" else "left")
    ax.tick_params(colors=fg, labelsize=9)
    ax.xaxis.label.set_color(fg); ax.yaxis.label.set_color(fg)
    for spine in ax.spines.values(): spine.set_visible(False)
    fig.tight_layout(pad=2.2)
    return fig
