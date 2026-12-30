# Expense Tracker CLI

A lightweight Python command-line application for logging daily expenses, viewing transaction history, and generating category-wise spending summaries with persistent JSON storage.

## Features

- **Persistent JSON Storage:** Automatically saves and loads records from `expense_tracker.json` in the project directory using `pathlib`.
- **Safe Error Handling:** Handles missing or empty/corrupted JSON files (`FileNotFoundError`, `json.JSONDecodeError`) without crashing.
- **Input Validation:** Rejects non-numeric, zero, or negative amounts and asks for confirmation (`y/n`) before saving each entry.
- **Automatic Date Stamping:** Logs every expense with today's date (`YYYY-MM-DD`) using Python's built-in `datetime` module.
- **Spending Summary:** Calculates the grand total spent and breaks down totals by category.

## How to Run

1. Make sure Python 3 is installed on your machine.
2. Clone or download this repository.
3. Open a terminal in the project folder and run:

```bash
python expense_tracker.py.
```