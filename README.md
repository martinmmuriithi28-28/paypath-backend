# PayPath Backend

PayPath is a loan tracking and planning app that shows Kenyans what they owe, when it is due, and which loan to pay first, and warns them before they take a loan they can't afford.

This repository is the Python backend: borrowers, lenders, loans and payments, managed from the command line and saved in a JSON file.

## Features

- Add borrowers, lenders, loans and payments
- View borrowers, lenders and loans with their balances
- Update a loan's due date or delete a loan
- Input validation and error handling
- Data saved to `db.json`; errors logged to `error_log.txt`

## Structure

- `main.py` - starts the app
- `cli.py` - menu and screens
- `tracker.py` - app logic
- `storage.py` - saves and loads `db.json`
- `validators.py`, `logger.py` - input checks and error log
- `models/` - `Person`, `Borrower`, `Lender`, `Loan`, `Payment`

## Setup and run

Requires Python 3.
