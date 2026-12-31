# LabScope

LabScope is a Python command-line tool for analyzing measurements stored in a CSV file. Choose two numeric columns, fit a straight line, and save a plot and JSON summary.

## Features

- Select CSV columns by header name
- Report missing columns and invalid values clearly
- Calculate a linear least-squares fit and R-squared
- Save a labeled plot and machine-readable JSON summary

## Requirements

- Python 3.10 or newer

## Install

From the project folder, create a virtual environment and install LabScope:

    py -3 -m venv .venv
    .\.venv\Scripts\python.exe -m pip install -e .

## Run

    .\.venv\Scripts\python.exe -m labscope analyze examples/linear_measurements.csv --x time_s --y voltage_v --output results

LabScope prints the fitted equation and creates:

- `results/plot.png` — measurements and fitted line
- `results/summary.json` — fit parameters and metadata

## Example result

> Fit: voltage_v = 0.988 * time_s + 0.09  
> R-squared: 0.999176 | data points: 6

The included CSV contains sample data. These example points closely follow a straight line.

## How the fit works

LabScope fits `y = slope * x + intercept` using unweighted linear least squares. It does not currently account for measurement uncertainties or fit nonlinear models.

## Project layout

- `examples/linear_measurements.csv` — sample input data
- `src/labscope/` — application source code

## Planned improvements

- Support uncertainty columns and weighted fitting
- Add other fit models
- Export residuals for further analysis

## License

MIT. See `LICENSE`.
