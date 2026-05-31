import tkinter as tk
from tkinter import messagebox

total_spent = 0.0
expenses = []


def add_expense():
    global total_spent

    amount_text = amount_entry.get()

    if amount_text == "":
        messagebox.showwarning("Warning", "Please enter an expense amount.")
        return

    try:
        amount = float(amount_text)

        if amount <= 0:
            messagebox.showwarning("Warning", "Amount must be greater than 0.")
            return

        expenses.append(amount)
        total_spent += amount

        expense_list.insert(tk.END, f"₹{amount:.2f}")
        total_label.config(text=f"Total Spent: ₹{total_spent:.2f}")

        amount_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Please enter numbers only.")


def delete_expense():
    global total_spent

    selected = expense_list.curselection()

    if not selected:
        messagebox.showwarning("Warning", "Please select an expense to delete.")
        return

    index = selected[0]
    amount = expenses[index]

    total_spent -= amount
    expenses.pop(index)
    expense_list.delete(index)

    total_label.config(text=f"Total Spent: ₹{total_spent:.2f}")


def clear_all():
    global total_spent

    expenses.clear()
    total_spent = 0.0
    expense_list.delete(0, tk.END)
    total_label.config(text="Total Spent: ₹0.00")


# Main window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("450x500")
root.configure(bg="#eaf4f4")

# Heading
title_label = tk.Label(
    root,
    text="Expense Tracker",
    font=("Arial", 24, "bold"),
    bg="#eaf4f4",
    fg="#1d3557"
)
title_label.pack(pady=20)

# Input label
amount_label = tk.Label(
    root,
    text="Enter Expense Amount:",
    font=("Arial", 13),
    bg="#eaf4f4"
)
amount_label.pack()

# Input box
amount_entry = tk.Entry(root, font=("Arial", 14), width=25)
amount_entry.pack(pady=10)

# Add button
add_button = tk.Button(
    root,
    text="Add Expense",
    font=("Arial", 13, "bold"),
    bg="#2a9d8f",
    fg="white",
    width=18,
    command=add_expense
)
add_button.pack(pady=10)

# Expense list
expense_list = tk.Listbox(root, font=("Arial", 13), width=30, height=8)
expense_list.pack(pady=10)

# Total display
total_label = tk.Label(
    root,
    text="Total Spent: ₹0.00",
    font=("Arial", 18, "bold"),
    bg="#eaf4f4",
    fg="#e63946"
)
total_label.pack(pady=15)

# Delete button
delete_button = tk.Button(
    root,
    text="Delete Selected",
    font=("Arial", 12),
    bg="#f4a261",
    fg="white",
    width=18,
    command=delete_expense
)
delete_button.pack(pady=5)

# Clear button
clear_button = tk.Button(
    root,
    text="Clear All",
    font=("Arial", 12),
    bg="#e76f51",
    fg="white",
    width=18,
    command=clear_all
)
clear_button.pack(pady=5)

# Exit button
exit_button = tk.Button(
    root,
    text="Exit",
    font=("Arial", 12),
    bg="#264653",
    fg="white",
    width=18,
    command=root.destroy
)
exit_button.pack(pady=5)

root.mainloop()