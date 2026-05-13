from tkinter import *
from tkinter import messagebox
from db import conn, cursor

def book_ticket():

    name = customer_name.get()
    phone_number = phone.get()
    movie = movie_name.get()
    seat_count = seats.get()

    # Insert customer
    customer_query = """
    INSERT INTO customers
    (customer_name, phone)
    VALUES (%s, %s)
    """

    customer_values = (
        name,
        phone_number
    )

    cursor.execute(
        customer_query,
        customer_values
    )

    conn.commit()

    customer_id = cursor.lastrowid

    # Get movie details
    cursor.execute(
        "SELECT movie_id, ticket_price FROM movies WHERE movie_name=%s",
        (movie,)
    )

    movie_data = cursor.fetchone()

    if movie_data:

        movie_id = movie_data[0]
        ticket_price = movie_data[1]

        total_price = (
            int(seat_count)
            * int(ticket_price)
        )

        booking_query = """
        INSERT INTO bookings
        (customer_id, movie_id, seats, total_price)
        VALUES (%s, %s, %s, %s)
        """

        booking_values = (
            customer_id,
            movie_id,
            seat_count,
            total_price
        )

        cursor.execute(
            booking_query,
            booking_values
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Ticket Booked Successfully"
        )

window = Tk()

window.title("Book Ticket")
window.geometry("400x400")

Label(window, text="Customer Name").pack()
customer_name = Entry(window)
customer_name.pack()

Label(window, text="Phone Number").pack()
phone = Entry(window)
phone.pack()

Label(window, text="Movie Name").pack()
movie_name = Entry(window)
movie_name.pack()

Label(window, text="Seats").pack()
seats = Entry(window)
seats.pack()

Button(
    window,
    text="Book Ticket",
    command=book_ticket
).pack(pady=20)

window.mainloop()