# PayPath Backend

PayPath is a loan tracking and planning app that shows Kenyans what they owe, when it is due, and which loan to pay first, and warns them before they take a loan they can't afford.

This repository is the Python backend: borrowers, lenders, loans and payments, managed from the command line and saved in a JSON file.

## How it works (OOP explained simply)

**Inheritance** means a child class gets everything its parent has.
`Person` is the parent. It holds what every person has: an id, a name and a phone number. `Borrower` and `Lender` are children of `Person`, so they get those for free and only add their own extras, like their list of loans. We wrote the shared code once, in `models/person.py`.

**Encapsulation** means protecting data so it can't be changed carelessly.
- A person's name is kept in `_name`. To change it, you must go through the `name` property, which refuses an empty name.
- A loan's `balance` can't be set directly. It only goes down when `make_payment()` is called, which checks the payment first.

**One-to-many** means one object owns many of another.
- One borrower can have many loans (`borrower.loans`).
- One lender can give many loans (`lender.loans`).
- One loan can have many payments (`loan.payments`).

**Many-to-many** means both sides can have many of each other.
One borrower can owe many lenders, and one lender can lend to many borrowers. The `Loan` class is the link in the middle: each loan connects one borrower and one lender. `Lender.get_borrowers()` shows all the borrowers connected to a lender.

**Saving the links:** in `db.json` a loan stores `borrower_id` and `lender_id`, and a payment stores `loan_id`. When the app starts, `storage.py` reads these ids and reconnects the objects.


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
