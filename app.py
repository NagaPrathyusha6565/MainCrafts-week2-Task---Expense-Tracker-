import tkinter as tk
from tkinter import messagebox, ttk
import csv
import os

FILE_NAME = "expenses.csv"

# Create CSV file if it doesn't exist
def initialize_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Description", "Amount"])

# Add Expense
def add_expense():
    description = desc_entry.get().strip()
    amount = amount_entry.get().strip()

    if not description or not amount:
        messagebox.showerror("Error", "Please fill all fields")
        return

    try:
        amount = float(amount)

        with open(FILE_NAME, mode='a', newline='') as file:
            writer = csv.writer(file)
            writer.writerow([description, amount])

        messagebox.showinfo("Success", "Expense saved successfully!")

        desc_entry.delete(0, tk.END)
        amount_entry.delete(0, tk.END)

        load_expenses()

    except ValueError:
        messagebox.showerror("Error", "Amount must be a number")

# Load Expenses into Table
def load_expenses():
    for row in tree.get_children():
        tree.delete(row)

    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            next(reader)

            for i, row in enumerate(reader, start=1):
                tree.insert("", tk.END, values=(i, row[0], f"₹{row[1]}"))
    except FileNotFoundError:
        pass

# View Total Expenses
def view_total():
    total = 0

    try:
        with open(FILE_NAME, mode='r') as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                total += float(row[1])

        messagebox.showinfo("Total Expenses", f"Total Spent: ₹{total:.2f}")

    except Exception:
        messagebox.showerror("Error", "Unable to calculate total")

# Initialize CSV file
initialize_file()

# Main Window
root = tk.Tk()
root.title("Expense Tracker")
root.geometry("600x500")
root.resizable(False, False)

# Heading
title_label = tk.Label(
    root,
    text="Expense Tracker",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=10)

# Input Frame
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Description:").grid(row=0, column=0, padx=5, pady=5)

desc_entry = tk.Entry(input_frame, width=30)
desc_entry.grid(row=0, column=1, padx=5)

tk.Label(input_frame, text="Amount:").grid(row=1, column=0, padx=5, pady=5)

amount_entry = tk.Entry(input_frame, width=30)
amount_entry.grid(row=1, column=1, padx=5)

# Buttons Frame
button_frame = tk.Frame(root)
button_frame.pack(pady=10)

add_btn = tk.Button(
    button_frame,
    text="Add Expense",
    command=add_expense,
    width=15
)
add_btn.grid(row=0, column=0, padx=10)

total_btn = tk.Button(
    button_frame,
    text="View Total",
    command=view_total,
    width=15
)
total_btn.grid(row=0, column=1, padx=10)

# Table
columns = ("S.No", "Description", "Amount")

tree = ttk.Treeview(root, columns=columns, show="headings", height=15)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, anchor="center")

tree.pack(pady=10, fill="both", expand=True)

# Load Existing Expenses
load_expenses()

# Run Application
root.mainloop()