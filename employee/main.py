from tkinter import *
from tkinter import ttk, messagebox
from db import Database

db = Database()

root = Tk()
root.title("Indigo Airline Booking System")
root.geometry("1200x700")

# Variables
name = StringVar()
flight = StringVar()
source = StringVar()
destination = StringVar()
date = StringVar()
price = StringVar()

# ================= UI =================
Label(root, text="Indigo Airline Booking System",
      font=("Arial", 20, "bold")).pack(pady=10)

frame = Frame(root)
frame.pack(pady=10)

# Inputs
Entry(frame, textvariable=name, width=20).grid(row=0, column=0, padx=5)
Entry(frame, textvariable=flight, width=20).grid(row=0, column=1, padx=5)
Entry(frame, textvariable=source, width=20).grid(row=0, column=2, padx=5)
Entry(frame, textvariable=destination, width=20).grid(row=0, column=3, padx=5)
Entry(frame, textvariable=date, width=20).grid(row=0, column=4, padx=5)
Entry(frame, textvariable=price, width=20).grid(row=0, column=5, padx=5)

# ================= Functions =================
def add_booking():
    if name.get() == "" or flight.get() == "":
        messagebox.showerror("Error", "Fill all fields")
        return

    db.insert_booking(
        name.get(),
        flight.get(),
        source.get(),
        destination.get(),
        date.get(),
        price.get()
    )

    messagebox.showinfo("Success", "Booking Added")
    show_data()


def show_data():
    tv.delete(*tv.get_children())
    for row in db.fetch_all():
        tv.insert("", END, values=row)


def delete_booking():
    selected = tv.focus()
    if not selected:
        messagebox.showerror("Error", "Select a record")
        return

    data = tv.item(selected)
    db.delete(data["values"][0])
    show_data()

# ================= Buttons =================
Button(root, text="Add Booking", command=add_booking,
       bg="green", fg="white").pack(pady=5)

Button(root, text="Delete Booking", command=delete_booking,
       bg="red", fg="white").pack(pady=5)

# ================= Table =================
tv = ttk.Treeview(root, columns=(1,2,3,4,5,6,7), show="headings")

tv.heading(1, text="ID")
tv.heading(2, text="Name")
tv.heading(3, text="Flight")
tv.heading(4, text="Source")
tv.heading(5, text="Destination")
tv.heading(6, text="Date")
tv.heading(7, text="Price")

tv.pack(fill=BOTH, expand=True)

show_data()

root.mainloop()