# Personal Expense Tracker

A command-line Python application to log daily expenses, view spending
summaries, and persist data between runs using a JSON file.

Built for: **VaultofCodes Internship — Python Programming Domain — Mini Project 3**

## Features

1. **Add Expense** — log amount, category, and date (auto or manual).
2. **View All Expenses** — clean tabular view of every record.
3. **View Summary**
   - Total spending by category (and lookup for a specific category)
   - Total overall spending (with average per transaction)
   - Spending over time — daily / weekly (last 7 days) / monthly
4. **Data Persistence** — all expenses are saved to `data/expenses.json`
   and automatically reloaded the next time you run the program.
5. **Bonus features**
   - Edit an existing expense (amount / category / date)
   - Delete an expense
   - Visual charts (bar + pie) of spending by category using `matplotlib`

## How to Run

Requires Python 3.7+.

```bash
python expense_tracker.py
```

You'll see a menu like this:

```
========================================
   💵  PERSONAL EXPENSE TRACKER  💵
========================================
1. Add Expense
2. View All Expenses
3. View Summary
4. Edit Expense
5. Delete Expense
6. Show Chart (bonus)
7. Exit
========================================
```

Just enter the number of the option you want and follow the prompts.

## Optional: Enable the Chart Feature

The chart bonus feature needs `matplotlib`. Install it with:

```bash
pip install matplotlib
```

If it isn't installed, the program still works fine — it will just print
a friendly message when you choose option 6 instead of crashing.

## Data Storage

Expenses are stored in `data/expenses.json` in this format:

```json
[
    {
        "id": 1,
        "amount": 250.0,
        "category": "Food",
        "date": "2025-01-10"
    }
]
```

The `data` folder and file are created automatically the first time you
add an expense — you don't need to create them yourself.

## Project Structure

```
expense_tracker/
├── expense_tracker.py   # main program (all logic + functions)
├── data/
│   └── expenses.json    # auto-created data file (persistence)
└── README.md            # this file
```
