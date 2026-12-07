# Personal Expense Tracker

A small menu-driven Python program that helps a student record daily expenses, see where the money goes, and check the spending against a monthly budget.

Made for the course **Computational Thinking and Programming (2026CSAE100)**.

## Features

- **Add expense** with validation (date, category, amount). Wrong categories, text amounts, zero and negative amounts are rejected.
- **Save and load** all expenses in a CSV file (`expenses.csv`).
- **View all** saved expenses (One-time or Recurring).
- **Category totals** shown as a text bar chart, highest first.
- **Budget check** against a monthly budget (Rs.5000) with a status: `OK`, `WARNING` (80% or more) or `OVER BUDGET` (above 100%).

## How to run

1. Install Python 3 (no extra libraries are needed).
2. Keep `expense_tracker.py` and `expenses.csv` in the same folder.
3. Open a terminal in that folder and run:

```
python expense_tracker.py
```

If `expenses.csv` is missing, the program starts with an empty list and creates the file when you add your first expense.


## Project structure

| File | Purpose |
|---|---|
| `expense_tracker.py` | The program |
| `expenses.csv` | Sample data (12 expenses, November 2026) |
| `README.md` | This file |

## Python concepts used

- Variables, data types and constants
- `if` / `elif` / `else` and `while` / `for` loops
- List, tuple and dictionary
- Functions
- Classes: `Expense` (private data, validation in `set_amount()`) and `RecurringExpense` (inheritance, overrides `get_kind()`)
- File handling with the `csv` module
- Exception handling (`ValueError`, `FileNotFoundError`, `IndexError`)

## Testing

Tested with normal, boundary and invalid inputs: valid expense, amount `0.01`, amount `0`, negative amount, text amount, unknown category, missing data file, and the three budget statuses (`OK`, `WARNING`, `OVER BUDGET`).

## Possible improvements

- Edit and delete an existing expense
- Separate budgets for each category
