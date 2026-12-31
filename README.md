# LabScope

LabScope is a small Python command-line tool for inspecting lab measurements stored in CSV files. It checks the selected columns, calculates a linear least-squares fit, and writes a plot and JSON summary so results are easy to review and share.

## Features

- Select the independent and dependent columns by name
- Report useful input errors for missing columns and invalid values
- Calculate slope, intercept, and coefficient of determination (R²)
- Save a labeled PNG plot and a machine-readable JSON summary

## Requirements

- Python 3.10 or newer

## Setup

```bash
python -m venv .venv
```

Activate the environment, then install the project:

```bash
python -m pip install -e .
```

## Usage

```bash
labscope analyze examples/linear_measurements.csv --x time_s --y voltage_v --output results
```

The command creates `results/plot.png` and `results/summary.json`. The CSV needs a header row and numeric values in the selected columns.

To use the module without installing the command entry point:

```bash
python -m labscope analyze examples/linear_measurements.csv --x time_s --y voltage_v --output results
```

## Example output

The included sample data represents a linear measurement with small deviations. A successful run prints the fitted equation and R², then saves the plot and summary to the output directory.

## Project layout

```text
src/labscope/       Command-line application
examples/           Small sample CSV file
```

## Next improvements

- Add uncertainty columns and weighted fitting
- Support additional fit models
- Add CSV export of residuals

## License

MIT. See `LICENSE`.
