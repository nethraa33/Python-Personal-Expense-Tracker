# Personal Expense Tracker with CSV

## Project Overview
The Personal Expense Tracker is a Python-based application that helps users record and manage their daily expenses by category. It stores expense records in a CSV file so that the data remains available even after restarting the program.

## Features
- Add new expenses.
- View all recorded expenses.
- Filter expenses by category.
- View total expenses for each category.
- Validate dates and expense amounts.
- Store expense records in a CSV file.

## Technologies Used
- Python
- CSV Module
- VS Code

## Project Files
- `expense_tracker.py` – Main Python application.
- `expenses.csv` – Stores expense records.
- `README.md` – Project documentation.

## How to Run
1. Install Python on your computer.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python expense_tracker.py
```

## Sample Expense Categories
- Food
- Dress
- Travel
- Education
- Shopping
- Entertainment
- Health

## Learning Outcomes
- Reading and writing CSV files.
- Validating dates and amounts.
- Grouping and totaling expenses.
- Creating a menu-driven Python application.

## Problem Fixed
Initially, invalid or empty amount inputs caused the expense entry to fail. I handled this using exception handling and amount validation to ensure that only valid positive amounts are saved.

## Author
Python Programming InternCircle Project 03