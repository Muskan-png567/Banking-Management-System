import tkinter as tk
from tkinter import messagebox
import mysql.connector

# ---------- Database Functions ----------

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="12345",   # change if needed
        database="bank_system"
    )

# ---------- Add Customer ----------
def add_customer():
    name = entry_name.get()
    email = entry_email.get()
    phone = entry_phone.get()
    address = entry_address.get()

    if name == "" or email == "" or phone == "" or address == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO customers (name, email, phone, address) VALUES (%s, %s, %s, %s)",
            (name, email, phone, address)
        )
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", "✅ Customer added successfully!")

        entry_name.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_phone.delete(0, tk.END)
        entry_address.delete(0, tk.END)
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Something went wrong:\n{err}")

# ---------- View All Customers ----------
def view_customers():
    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM customers")
        rows = cursor.fetchall()
        conn.close()

        view_win = tk.Toplevel(root)
        view_win.title("📋 All Customers")
        view_win.geometry("650x400")
        view_win.config(bg="#1a1a2e")

        tk.Label(view_win, text="All Customers", font=("Helvetica", 16, "bold"), bg="#6a0dad", fg="white", pady=10).pack(fill="x")

        text_box = tk.Text(view_win, bg="#eaeaea", font=("Consolas", 11))
        text_box.pack(fill="both", expand=True, padx=10, pady=10)

        if rows:
            for row in rows:
                text_box.insert(tk.END, f"ID: {row[0]} | Name: {row[1]} | Email: {row[2]} | Phone: {row[3]} | Address: {row[4]}\n")
        else:
            text_box.insert(tk.END, "No customers found.")
    except mysql.connector.Error as err:
        messagebox.showerror("Error", f"Unable to fetch data:\n{err}")

# ---------- Search Customer ----------
def search_customer():
    search = entry_search.get()
    if search == "":
        messagebox.showerror("Error", "Please enter a name or ID!")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM customers WHERE name LIKE %s OR cust_id LIKE %s",
                       (f"%{search}%", f"%{search}%"))
        rows = cursor.fetchall()
        conn.close()

        result_text.delete("1.0", tk.END)
        if rows:
            for row in rows:
                result_text.insert(tk.END, f"ID: {row[0]} | Name: {row[1]} | Email: {row[2]} | Phone: {row[3]} | Address: {row[4]}\n")
        else:
            result_text.insert(tk.END, "No matching customer found.")
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Something went wrong:\n{err}")

# ---------- GUI DESIGN ----------
root = tk.Tk()
root.title("💜 Banking System 💳")
root.geometry("650x650")
root.config(bg="#1a1a2e")

# ---------- Title ----------
title_frame = tk.Frame(root, bg="#6a0dad", pady=15)
title_frame.pack(fill="x")

title_label = tk.Label(
    title_frame,
    text="🏦 Bank Management System",
    font=("Helvetica", 18, "bold"),
    bg="#6a0dad",
    fg="white"
)
title_label.pack()

# ---------- Form ----------
form_frame = tk.Frame(root, bg="#16213e", padx=20, pady=20)
form_frame.pack(pady=20)

label_style = {"bg": "#16213e", "fg": "white", "font": ("Helvetica", 12, "bold")}
entry_style = {"bg": "#eaeaea", "font": ("Helvetica", 11)}

tk.Label(form_frame, text="Customer Name:", **label_style).grid(row=0, column=0, sticky="w", pady=5)
entry_name = tk.Entry(form_frame, **entry_style, width=30)
entry_name.grid(row=0, column=1, pady=5)

tk.Label(form_frame, text="Email:", **label_style).grid(row=1, column=0, sticky="w", pady=5)
entry_email = tk.Entry(form_frame, **entry_style, width=30)
entry_email.grid(row=1, column=1, pady=5)

tk.Label(form_frame, text="Phone:", **label_style).grid(row=2, column=0, sticky="w", pady=5)
entry_phone = tk.Entry(form_frame, **entry_style, width=30)
entry_phone.grid(row=2, column=1, pady=5)

tk.Label(form_frame, text="Address:", **label_style).grid(row=3, column=0, sticky="w", pady=5)
entry_address = tk.Entry(form_frame, **entry_style, width=30)
entry_address.grid(row=3, column=1, pady=5)

# ---------- Buttons ----------
btn_frame = tk.Frame(root, bg="#1a1a2e")
btn_frame.pack()

add_btn = tk.Button(
    btn_frame,
    text="➕ Add Customer",
    command=add_customer,
    bg="#9b59b6",
    fg="white",
    font=("Helvetica", 13, "bold"),
    width=18,
    relief="raised",
    bd=3
)
add_btn.grid(row=0, column=0, padx=10, pady=10)

view_btn = tk.Button(
    btn_frame,
    text="📋 View Customers",
    command=view_customers,
    bg="#6a0dad",
    fg="white",
    font=("Helvetica", 13, "bold"),
    width=18,
    relief="raised",
    bd=3
)
view_btn.grid(row=0, column=1, padx=10, pady=10)

# ---------- Search Section ----------
search_frame = tk.Frame(root, bg="#16213e", padx=15, pady=15)
search_frame.pack(pady=15)

tk.Label(search_frame, text="🔍 Search Customer:", **label_style).grid(row=0, column=0, padx=5)
entry_search = tk.Entry(search_frame, **entry_style, width=25)
entry_search.grid(row=0, column=1, padx=5)
search_btn = tk.Button(search_frame, text="Search", command=search_customer, bg="#9b59b6", fg="white", font=("Helvetica", 11, "bold"))
search_btn.grid(row=0, column=2, padx=5)

result_text = tk.Text(search_frame, bg="#eaeaea", font=("Consolas", 10), height=7, width=60)
result_text.grid(row=1, column=0, columnspan=3, pady=10)



root.mainloop()
