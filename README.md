# Expense Report Automation with Charts

A beginner-friendly Python project that reads expense records from a CSV file, validates the data, calculates monthly and category totals, finds the three largest expenses in each month, and creates charts plus a text summary.

## Features

- Reads any CSV with the required columns: `date`, `category`, `amount`, `note`.
- Skips rows with invalid dates, missing/non-numeric amounts, negative amounts, or missing categories.
- Reports how many rows were skipped.
- Calculates monthly totals and category totals.
- Lists the three largest expenses for every month.
- Saves a category bar chart, monthly spending line chart, and text summary.
- Uses a command-line argument for the input CSV file.

## Project structure

```text
expense-report-automation/
├── expense_report.py
├── sample_expenses.csv
├── category_totals.png
├── monthly_spending.png
├── expense_summary.txt
└── README.md
```

## Requirements

- Python 3.9+
- pandas
- matplotlib

Install dependencies:

```bash
python -m pip install pandas matplotlib
```

## CSV format

The CSV must contain these four column names:

| Column | Meaning | Example |
|---|---|---|
| `date` | Expense date in a readable date format | `2026-01-02` |
| `category` | Expense category | `Food` |
| `amount` | Expense amount as a number | `180` |
| `note` | Short description | `Breakfast` |

Example:

```csv
date,category,amount,note
2026-01-02,Food,180,Breakfast
2026-01-03,Transport,75,Bus fare
```

Rows with missing or non-numeric amounts, negative amounts, invalid dates, or missing categories are skipped. An amount of zero is accepted.

## How to run

From the project folder:

```bash
python expense_report.py sample_expenses.csv
```

To choose a different output folder:

```bash
python expense_report.py your_file.csv --output-dir my_report
```

The output folder contains:

- `category_totals.png` — bar chart of spending by category.
- `monthly_spending.png` — line chart of spending by month.
- `expense_summary.txt` — skipped-row count, monthly totals, category totals, and top three expenses per month.

## Sample data result

The included sample contains 45 valid expense rows and 3 intentionally invalid rows, so the script reports 3 skipped rows. Run the command above to regenerate all outputs.

## Repeatability check

The calculations and ordering are deterministic. Running the same command with the same CSV produces the same report values and chart content. The script does not modify the input CSV.

## Push to a public GitHub repository

1. Create a new repository on GitHub, for example `expense-report-automation`.
2. Keep it **Public**.
3. In Terminal, move into this project folder.
4. Run:

```bash
git init
git add .
git commit -m "Add expense report automation project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/expense-report-automation.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your GitHub username. Do not upload passwords, API keys, or private financial data.
