from tkinter import *
from tkinter import messagebox
from db import conn, cursor

def cancel_ticket():

    booking_id = booking_entry.get()

    if booking_id == "":
        messagebox.showerror(
            "Error",
            "Please enter Booking ID"
        )
        return

    query = """
    DELETE FROM bookings
    WHERE booking_id = %s
    """

    cursor.execute(
        query,
        (int(booking_id),)
    )

    conn.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo(
            "Success",
            "Ticket Cancelled Successfully"
        )
    else:
        messagebox.showerror(
            "Error",
            "Booking ID not found"
        )

window = Tk()

window.title("Cancel Ticket")
window.geometry("400x250")

heading = Label(
    window,
    text="Cancel Ticket",
    font=("Arial", 18, "bold")
)

heading.pack(pady=20)

Label(
    window,
    text="Enter Booking ID"
).pack()

booking_entry = Entry(window)
booking_entry.pack()

Button(
    window,
    text="Cancel Ticket",
    command=cancel_ticket
).pack(pady=20)

window.mainloop()