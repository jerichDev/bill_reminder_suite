# Encapsulation Lab #6 — Bank Account Management System

## Overview

This project demonstrates **OOP encapsulation** using a `BankAccount` class. It models a simple bank account while enforcing:

- **Private data** (data hiding with `__private` attributes)
- **Controlled access** using getters only
- **Validation** and **error handling** inside transaction methods

## File(s)

- `Arcenal_Sabatin_lab6.py` — Implementation + example usage
- `Arcenal_Sabatin_lab6.pdf` — Lab instructions / reference
- `README.md` — Project summary

## Requirements Implemented

- **Private Attributes**
  - `__account_number`
  - `__account_name`
  - `__balance`
  - `__pin`
  - `__transactions` (transaction history)

- **Getter Methods (Controlled Access)**
  - `get_account_number()`
  - `get_account_name()`
  - `get_balance()`
  - `get_transaction_history()` (read-only)

- **Transaction Methods (Validation + Encapsulation Rules)**
  - `deposit(amount)`
    - Rejects `amount <= 0`
    - Updates balance only through the method
  - `withdraw(amount, pin)`
    - Rejects `amount <= 0`
    - Requires correct PIN (via private `__verify_pin`)
    - Prevents overdraft (`amount > balance` raises an error)
  - `apply_interest(rate)`
    - Rejects negative `rate`
    - Applies interest to balance

## Class API

### `BankAccount(account_number, account_name, initial_balance, pin)`

Creates a new bank account.

### Public Methods

- `get_account_number() -> str`
- `get_account_name() -> str`
- `get_balance() -> float|int`
- `deposit(amount)`
- `withdraw(amount, pin)`
- `apply_interest(rate)`
- `get_transaction_history() -> tuple`

## Example Usage (from `Arcenal_Sabatin_lab6.py`)

```python
acc_1 = BankAccount('12345', 'JEEM6969', 1000, 4321)
acc_1.deposit(500)
print(acc_1.get_balance())  # 1500
acc_1.withdraw(700, 4321)
print(acc_1.get_balance())  # 800
print(acc_1.apply_interest(0.05))
print("Transaction History (acc1):")
print(acc_1.get_transaction_history())
```

## Notes

- Balance is **never modified directly** outside class methods.
- Invalid operations raise `ValueError` with descriptive messages.
- Transaction history is stored privately and exposed as a **read-only tuple**.
