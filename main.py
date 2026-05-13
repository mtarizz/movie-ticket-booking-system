from tkinter import *
import os

def open_add_movie():
    os.system("py add_movie.py")

def open_book_ticket():
    os.system("py book_ticket.py")

def open_view_booking():
    os.system("py view_booking.py")

def open_cancel_ticket():
    os.system("py cancel_ticket.py")

root = Tk()

root.title("Movie Ticket Booking System")
root.geometry("700x500")
root.config(bg="black")

heading = Label(
    root,
    text="MOVIE TICKET BOOKING SYSTEM",
    font=("Arial", 22, "bold"),
    bg="black",
    fg="gold"
)

heading.pack(pady=20)

btn1 = Button(
    root,
    text="Add Movie",
    width=20,
    height=2,
    font=("Arial", 12),
    command=open_add_movie
)
btn1.pack(pady=10)

btn2 = Button(
    root,
    text="Book Ticket",
    width=20,
    height=2,
    font=("Arial", 12),
    command=open_book_ticket
)
btn2.pack(pady=10)

btn3 = Button(
    root,
    text="View Booking",
    width=20,
    height=2,
    font=("Arial", 12),
    command=open_view_booking
)
btn3.pack(pady=10)

btn4 = Button(
    root,
    text="Cancel Ticket",
    width=20,
    height=2,
    font=("Arial", 12),
    command=open_cancel_ticket
)
btn4.pack(pady=10)

root.mainloop()