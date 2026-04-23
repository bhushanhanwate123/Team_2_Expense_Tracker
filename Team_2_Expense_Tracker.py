import tkinter as tk                          # gui library
from tkinter import messagebox               # popup messages
import sqlite3 as sq3                        # database
import csv                                  # csv file handling

con = sq3.connect("practice_expense.db")     # connect database
curse = con.cursor()                         # create cursor is the object that helps to run in python envourment
                                            # create table for expenses
curse.execute("""
create table if not exists expenses (
    id integer primary key autoincrement,
    date text,
    category text,
    amount real,
    note text
)
""")
con.commit()                                 # save changes

csv_file = "expenses.csv"                   # csv file name

def update_csv():                            # save data in csv file
    curse.execute("select date, category, amount, note from expenses")
    rows = curse.fetchall()

    with open(csv_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date", "category", "amount", "note"])
        writer.writerows(rows)

def add_expense():                           # add new expense
    d = date_entry.get()
    c = category_entry.get()
    a = amount_entry.get()
    n = note_entry.get()

    if d == "" or c == "" or a == "":         # check empty fields
        messagebox.showerror("error", "fill all fields")
        return

    try:
        a = float(a)                         # amount must be number
    except ValueError:
        messagebox.showerror("error", "invalid amount")
        return

    curse.execute(                           # insert data
        "insert into expenses (date, category, amount, note) values (?, ?, ?, ?)",
        (d, c, a, n)
    )
    con.commit()

    update_csv()                             # update files
    clear_fields()
    show_expenses()

def clear_fields():                          # clear input boxes
    date_entry.delete(0, tk.END)
    category_entry.delete(0, tk.END)
    amount_entry.delete(0, tk.END)
    note_entry.delete(0, tk.END)

def show_expenses():                         # show data on screen
    listbox.delete(0, tk.END)
    curse.execute("select date, category, amount, note from expenses order by date")
    rows = curse.fetchall()

    total = 0
    for r in rows:
        listbox.insert(tk.END, f"{r[0]} | {r[1]} | ₹{r[2]} | {r[3]}")
        total += r[2]

    total_label.config(text=f"Total Expense: ₹ {total}")

root = tk.Tk()                               # main window
root.title("Expense Tracker")
root.geometry("700x540")
root.configure(bg="#000c19")

tk.Label(root, text="Date (YYYY-MM-DD)").pack(anchor=tk.N,pady=10)
date_entry = tk.Entry(root)
date_entry.pack(anchor=tk.N,pady=10)

tk.Label(root, text="Category").pack(anchor=tk.N,pady=10)
category_entry = tk.Entry(root)
category_entry.pack(anchor=tk.N,pady=10)

tk.Label(root, text="Amount").pack(anchor=tk.N,pady=10)
amount_entry = tk.Entry(root)
amount_entry.pack(anchor=tk.N,pady=10)

tk.Label(root, text="Note").pack(anchor=tk.N,pady=10)
note_entry = tk.Entry(root)
note_entry.pack(anchor=tk.N,pady=10)

tk.Button(root, text="Add Expense", command=add_expense).pack()

listbox = tk.Listbox(root, width=55)
listbox.pack()

total_label = tk.Label(root, text="Total Expense: ₹ 0")
total_label.pack()

show_expenses()                              # load data
update_csv()
root.mainloop()                              # start app

