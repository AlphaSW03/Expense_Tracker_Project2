# Expense Tracker - DecodeLabs Project 2

## Project Overview

This is a simple **UI-based Expense Tracker** created for **DecodeLabs Python Programming Project 2**.

The project allows users to enter expense amounts, add them one by one, and view the **Total Spent** immediately. It uses the accumulator concept:

```python
total_spent = total_spent + new_expense
```

The application is built using **Python Tkinter**, so users can interact with it through a graphical window instead of only using the terminal.

---

## Features

- User-friendly graphical interface
- Add expense amount
- Display all added expenses
- Automatically calculate total spending
- Delete selected expense
- Clear all expenses
- Input validation for invalid values
- Error messages for empty or wrong input
- Exit button to close the application

---

## Technologies Used

- Python 3
- Tkinter library

Tkinter comes pre-installed with most Python installations, so no extra package installation is usually required.

---

## Project Requirement Covered

The DecodeLabs Project 2 requirement is to create an Expense Tracker where:

- Users enter expense amounts such as `100`, `50`, or `20`
- The program adds the values continuously
- The program displays the final **Total Spent**
- The logic uses math operations and an accumulator
- Invalid input is handled safely

This project fulfills those requirements using a clean UI-based solution.

---

## How to Run the Project

### Step 1: Save the Python File

Save the main Python code as:

```text
expenseTracker.py
```

### Step 2: Open Terminal or VS Code Terminal

Go to the folder where the file is saved.

### Step 3: Run the Program

Use this command:

```bash
python expenseTracker.py
```

or, if your system uses Python 3 separately:

```bash
python3 expenseTracker.py
```

---

## Important Note

This is a Tkinter GUI application. After running the file, the output will not appear inside the VS Code output panel. Instead, a separate desktop window will open.

If the terminal shows something like:

```text
[Done] exited with code=0
```

and no window appears, check that the code contains this line at the end:

```python
root.mainloop()
```

This line keeps the UI window open.

---

## Folder Structure

```text
Expense-Tracker/
│
├── expenseTracker.py
└── README.md
```

---

## Sample Usage

1. Open the application.
2. Enter an expense amount, for example `100`.
3. Click **Add Expense**.
4. Enter another amount, for example `50`.
5. The total will become `150`.
6. Select an expense and click **Delete Selected** to remove it.
7. Click **Clear All** to reset everything.

---

## Core Logic

The main logic of the project is based on an accumulator:

```python
total_spent += amount
```

Every time the user adds a new expense, the value is added to the previous total.

---

## Learning Outcome

Through this project, the following Python concepts are practiced:

- Variables
- Lists
- Functions
- Conditional statements
- Exception handling
- Accumulator pattern
- GUI development with Tkinter
- User input validation

---

## Author

Created as part of **DecodeLabs Python Programming Industrial Training Kit - Project 2**.
