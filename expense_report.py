#!/usr/bin/env python3
"""Generate a monthly expense report and charts from a CSV file."""

import argparse
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


REQUIRED_COLUMNS = {"date", "category", "amount", "note"}


def create_report(input_file: Path, output_dir: Path) -> None:
    """Read expenses, validate rows, and save summaries and charts."""
    data = pd.read_csv(input_file)

    missing_columns = REQUIRED_COLUMNS - set(data.columns)
    if missing_columns:
        raise ValueError(
            "CSV is missing required column(s): " + ", ".join(sorted(missing_columns))
        )

    original_count = len(data)
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["amount"] = pd.to_numeric(data["amount"], errors="coerce")

    # Skip rows with invalid dates, missing/non-numeric amounts, negative amounts,
    # or missing categories. Zero-value expenses are allowed.
    valid = (
        data["date"].notna()
        & data["amount"].notna()
        & (data["amount"] >= 0)
        & data["category"].notna()
        & (data["category"].astype(str).str.strip() != "")
    )
    skipped_count = int((~valid).sum())
    data = data.loc[valid].copy()

    if data.empty:
        raise ValueError("No valid expense rows were found in the CSV.")

    data["month"] = data["date"].dt.to_period("M").astype(str)
    output_dir.mkdir(parents=True, exist_ok=True)

    monthly_totals = data.groupby("month")["amount"].sum().sort_index()
    category_totals = data.groupby("category")["amount"].sum().sort_values(
        ascending=False, kind="stable"
    )

    # Stable sorting makes ties deterministic: date first, then note.
    top_expenses = {}
    for month, group in data.groupby("month", sort=True):
        top_expenses[month] = group.sort_values(
            ["amount", "date", "note"],
            ascending=[False, True, True],
            kind="stable"
        ).head(3)

    # Category totals bar chart
    fig, ax = plt.subplots(figsize=(9, 5))
    category_totals.sort_values(ascending=True, kind="stable").plot(
        kind="bar", ax=ax
    )
    ax.set_title("Total Spending by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Amount (₹)")
    ax.grid(axis="y", alpha=0.25)
    fig.tight_layout()
    fig.savefig(output_dir / "category_totals.png", dpi=150)
    plt.close(fig)

    # Monthly spending line chart
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(monthly_totals.index, monthly_totals.values, marker="o")
    ax.set_title("Monthly Spending")
    ax.set_xlabel("Month")
    ax.set_ylabel("Amount (₹)")
    ax.grid(True, alpha=0.25)
    fig.tight_layout()
    fig.savefig(output_dir / "monthly_spending.png", dpi=150)
    plt.close(fig)

    # Text summary
    lines = [
        "EXPENSE REPORT",
        "==============",
        f"Input file: {input_file.name}",
        f"Rows read: {original_count}",
        f"Rows skipped: {skipped_count}",
        f"Valid expense rows: {len(data)}",
        "",
        "MONTHLY TOTALS",
        "--------------",
    ]
    for month, total in monthly_totals.items():
        lines.append(f"{month}: ₹{total:,.2f}")

    lines += ["", "SPENDING BY CATEGORY", "---------------------"]
    for category, total in category_totals.items():
        lines.append(f"{category}: ₹{total:,.2f}")

    lines += ["", "TOP 3 EXPENSES EACH MONTH", "-------------------------"]
    for month, group in top_expenses.items():
        lines.append(month + ":")
        for _, row in group.iterrows():
            date = row["date"].strftime("%Y-%m-%d")
            lines.append(
                f"  {date} | {row['category']} | ₹{row['amount']:,.2f} | {row['note']}"
            )

    (output_dir / "expense_summary.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )

    print(f"Rows read: {original_count}")
    print(f"Rows skipped: {skipped_count}")
    print(f"Valid rows: {len(data)}")
    print(f"Report and charts saved in: {output_dir.resolve()}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Create an expense report and charts from a CSV file."
    )
    parser.add_argument(
        "csv_file",
        help="Path to a CSV containing date, category, amount, and note columns."
    )
    parser.add_argument(
        "-o", "--output-dir",
        default="expense_report_output",
        help="Folder for generated files (default: expense_report_output)."
    )
    args = parser.parse_args()
    create_report(Path(args.csv_file), Path(args.output_dir))


if __name__ == "__main__":
    main()
