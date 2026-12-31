"""Command-line interface for LabScope."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def load_columns(csv_path: Path, x_name: str, y_name: str) -> tuple[np.ndarray, np.ndarray]:
    """Read two numeric columns from a CSV file, with row-aware errors."""
    try:
        handle = csv_path.open("r", newline="", encoding="utf-8-sig")
    except OSError as exc:
        raise ValueError(f"could not open '{csv_path}': {exc}") from exc

    with handle:
        reader = csv.DictReader(handle)
        headers = reader.fieldnames
        if not headers:
            raise ValueError("the CSV is empty or has no header row")
        missing = [name for name in (x_name, y_name) if name not in headers]
        if missing:
            raise ValueError(
                f"column(s) not found: {', '.join(missing)}. Available columns: {', '.join(headers)}"
            )

        x_values: list[float] = []
        y_values: list[float] = []
        for line_number, row in enumerate(reader, start=2):
            try:
                x_value = float(row[x_name])
                y_value = float(row[y_name])
            except (TypeError, ValueError):
                raise ValueError(
                    f"row {line_number} has a missing or non-numeric value in '{x_name}' or '{y_name}'"
                ) from None
            if not math.isfinite(x_value) or not math.isfinite(y_value):
                raise ValueError(f"row {line_number} contains a non-finite value")
            x_values.append(x_value)
            y_values.append(y_value)

    if len(x_values) < 2:
        raise ValueError("at least two valid data rows are required")
    if len(set(x_values)) < 2:
        raise ValueError("the x column must contain at least two distinct values")
    return np.asarray(x_values), np.asarray(y_values)


def analyze(csv_path: Path, x_name: str, y_name: str, output_dir: Path) -> dict[str, float | int | str]:
    """Fit a straight line and save a plot and JSON summary."""
    x, y = load_columns(csv_path, x_name, y_name)
    slope, intercept = np.polyfit(x, y, deg=1)
    predicted = slope * x + intercept
    residuals = y - predicted
    total_sum_squares = float(np.sum((y - np.mean(y)) ** 2))
    residual_sum_squares = float(np.sum(residuals**2))
    r_squared = 1.0 if total_sum_squares == 0 else 1 - residual_sum_squares / total_sum_squares

    output_dir.mkdir(parents=True, exist_ok=True)
    plot_path = output_dir / "plot.png"
    summary_path = output_dir / "summary.json"

    order = np.argsort(x)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.scatter(x, y, label="Measurements", color="#1769aa", zorder=3)
    ax.plot(x[order], predicted[order], label="Linear fit", color="#d1495b")
    ax.set_xlabel(x_name)
    ax.set_ylabel(y_name)
    ax.set_title(f"{y_name} vs. {x_name}")
    ax.grid(True, alpha=0.25)
    ax.legend()
    fig.tight_layout()
    fig.savefig(plot_path, dpi=160)
    plt.close(fig)

    summary: dict[str, float | int | str] = {
        "input_file": str(csv_path),
        "x_column": x_name,
        "y_column": y_name,
        "data_points": int(x.size),
        "slope": float(slope),
        "intercept": float(intercept),
        "r_squared": float(r_squared),
        "residual_sum_squares": residual_sum_squares,
        "plot_file": str(plot_path),
    }
    summary_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="labscope", description="Analyze two columns of lab measurements.")
    subparsers = parser.add_subparsers(dest="command", required=True)
    analyze_parser = subparsers.add_parser("analyze", help="fit and plot a linear relationship")
    analyze_parser.add_argument("csv_file", type=Path, help="input CSV file with a header row")
    analyze_parser.add_argument("--x", required=True, dest="x_column", help="name of the independent column")
    analyze_parser.add_argument("--y", required=True, dest="y_column", help="name of the dependent column")
    analyze_parser.add_argument("--output", type=Path, default=Path("results"), help="directory for output files (default: results)")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    try:
        summary = analyze(args.csv_file, args.x_column, args.y_column, args.output)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        raise SystemExit(2) from exc

    print(f"Fit: {summary['y_column']} = {summary['slope']:.6g} * {summary['x_column']} + {summary['intercept']:.6g}")
    print(f"R²: {summary['r_squared']:.6f}  |  data points: {summary['data_points']}")
    print(f"Saved plot: {args.output / 'plot.png'}")
    print(f"Saved summary: {args.output / 'summary.json'}")


if __name__ == "__main__":
    main()
