# Expense-Tracker-Project
Simple Expense Tracker Python Program
# 💰 Expense Tracker

A simple **Python-based Expense Tracker** developed as part of the **DecodeLabs Python Programming – Project 2**.

## 📌 Project Overview

The Expense Tracker allows users to enter their expenses one by one and automatically calculates the **Total Spent**.

The project focuses on basic Python programming concepts such as:

* User input
* Mathematical operations
* Accumulator logic
* Loops
* Conditional statements
* Exception handling

## 🎯 Project Goal

The main goal of this project is to understand how numerical data can be continuously entered, stored, processed, and accumulated using Python.

The core calculation is:

```python
total = total + expense
```

## 🛠️ Technologies Used

* **Python 3**

## ✨ Features

* Enter multiple expenses
* Automatically calculate the running total
* Display the current total after each expense
* Enter `0` to finish the expense entry
* Prevent negative expense values
* Handle invalid inputs safely
* Display the final **Total Spent**

## ▶️ How to Run

1. Make sure Python 3 is installed on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code or any Python-supported editor.
4. Run the following command:

```bash
python expense_tracker.py
```

## 💻 Sample Output

```text
===== EXPENSE TRACKER =====
Enter your expenses one by one.
Enter 0 to finish.

Enter expense amount: ₹100
Expense added: ₹100.00
Current total: ₹100.00

Enter expense amount: ₹50
Expense added: ₹50.00
Current total: ₹150.00

Enter expense amount: ₹20
Expense added: ₹20.00
Current total: ₹170.00

Enter expense amount: ₹0

==========================
Total Spent: ₹170.00
==========================
```

## 📚 Concepts Learned

Through this project, I practiced:

* Python variables
* `input()` and `float()`
* `while` loop
* `if` conditions
* `break` and `continue`
* `try-except`
* Accumulator pattern
* Formatted output

## 📂 Project Structure

```text
Expense-Tracker/
│
├── expense_tracker.py
└── README.md
```

## 👩‍💻 Project

**DecodeLabs – Python Programming Project 2**

**Project:** Expense Tracker

---

⭐ This project demonstrates basic Python data processing and accumulation logic through a simple real-world expense tracking application.
