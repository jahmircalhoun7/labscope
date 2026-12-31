# LabScope

LabScope is a Python command-line tool for analyzing measurements stored in a CSV file. Select two numeric columns, fit a straight line, and save a plot plus a JSON summary.

## Features

- Select CSV columns by header name
- Get clear errors for missing columns and invalid values
- Calculate a linear least-squares fit and R²
- Save a labeled plot and machine-readable JSON summary

## Requirements

- Python 3.10 or newer

## Install

Create and activate a virtual environment, then install LabScope:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .

