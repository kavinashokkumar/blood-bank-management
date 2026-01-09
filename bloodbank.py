import sqlite3
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import tkinter.font as tkFont  # Import to handle custom font sizes

# --- DATABASE LOGIC ---
def init_db():
    conn = sqlite3.connect('blood_bank.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS donors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def add_donor():
    name, bg, phone = name_entry.get(), bg_combo.get(), phone_entry.get()
    if not name or not bg or not phone:
        messagebox.showwarning("Incomplete", "Please fill out all donor details.")
        return

    conn = sqlite3.connect('blood_bank.db')
    cursor = conn.cursor()
    cursor.execute("INSERT INTO donors (name, blood_group, phone) VALUES (?, ?, ?)", (name, bg, phone))
    conn.commit()
    conn.close()
    
    messagebox.showinfo("Success", f"Donor {name} added.")
    clear_entries()
    refresh_table()

def refresh_table(search_query=None):
    for item in tree.get_children():
        tree.delete(item)
    conn = sqlite3.connect('blood_bank.db')
    cursor = conn.cursor()
    if search_query:
        cursor.execute("SELECT * FROM donors WHERE blood_group LIKE ?", (f'%{search_query}%',))
    else:
        cursor.execute("SELECT * FROM donors")
    for row in cursor.fetchall():
        tree.insert('', END, values=(row[0], row[1], row[2], row[3]))
    conn.close()

def clear_entries():
    name_entry.delete(0, END)
    bg_combo.set('')
    phone_entry.delete(0, END)

# --- UI DESIGN ---
init_db()
root = Tk()
root.title("LifeStream | Blood Bank Management")
root.geometry("900x600") # Made window larger for larger text
root.configure(bg="#f5f5f5")

# 1. Define Font Styles
title_font = ("Helvetica", 24, "bold")
label_font = ("Arial", 14)
entry_font = ("Arial", 12)

# Global style for ttk widgets (Buttons and Combobox)
style = ttk.Style()
style.configure("TButton", font=("Arial", 12, "bold"))
style.configure("TEntry", font=("Arial", 12))
style.configure("Treeview.Heading", font=("Arial", 13, "bold"))
style.configure("Treeview", font=("Arial", 12), rowheight=30) # Increase row height for text

# Header
header = Frame(root, bg="#d32f2f", height=80)
header.pack(fill=X)
Label(header, text="BLOOD BANK MANAGEMENT", font=title_font, fg="white", bg="#d32f2f").pack(pady=20)

# Main Container
main_frame = Frame(root, bg="#f5f5f5", padx=30, pady=20)
main_frame.pack(fill=BOTH, expand=True)

# Left Side: Input Form
form_frame = LabelFrame(main_frame, text=" Add New Donor ", font=("Arial", 12, "bold"), padx=20, pady=20, bg="white")
form_frame.grid(row=0, column=0, sticky="nsew", padx=10)

Label(form_frame, text="Full Name:", font=label_font, bg="white").grid(row=0, column=0, sticky=W, pady=10)
name_entry = Entry(form_frame, font=entry_font, width=25) # Standard Entry for easier font control
name_entry.grid(row=0, column=1, pady=10)

Label(form_frame, text="Blood Group:", font=label_font, bg="white").grid(row=1, column=0, sticky=W, pady=10)
bg_combo = ttk.Combobox(form_frame, values=["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"], font=entry_font, width=23)
bg_combo.grid(row=1, column=1, pady=10)

Label(form_frame, text="Phone Number:", font=label_font, bg="white").grid(row=2, column=0, sticky=W, pady=10)
phone_entry = Entry(form_frame, font=entry_font, width=25)
phone_entry.grid(row=2, column=1, pady=10)

ttk.Button(form_frame, text="Save Donor", command=add_donor).grid(row=3, column=0, columnspan=2, pady=25)

# Right Side: Table
display_frame = Frame(main_frame, bg="#f5f5f5")
display_frame.grid(row=0, column=1, sticky="nsew", padx=10)

# Search Bar
search_frame = Frame(display_frame, bg="#f5f5f5")
search_frame.pack(fill=X, pady=(0, 15))
Label(search_frame, text="Filter by Group:", font=label_font, bg="#f5f5f5").pack(side=LEFT)
search_var = StringVar()
search_var.trace("w", lambda name, index, mode: refresh_table(search_var.get()))
Entry(search_frame, textvariable=search_var, font=entry_font).pack(side=LEFT, padx=10, fill=X, expand=True)

# Table (Treeview)
columns = ('ID', 'Name', 'Group', 'Phone')
tree = ttk.Treeview(display_frame, columns=columns, show='headings')
tree.heading('ID', text='ID')
tree.heading('Name', text='Name')
tree.heading('Group', text='Group')
tree.heading('Phone', text='Contact')

tree.column('ID', width=40)
tree.column('Name', width=150)
tree.column('Group', width=80)
tree.column('Phone', width=120)
tree.pack(fill=BOTH, expand=True)

refresh_table()
root.mainloop()