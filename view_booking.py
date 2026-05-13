from tkinter import *
from db import cursor

window = Tk()

window.title("View Bookings")
window.geometry("700x400")

heading = Label(
    window,
    text="BOOKING DETAILS",
    font=("Arial", 18, "bold")
)

heading.pack(pady=10)

text_box = Text(
    window,
    width=80,
    height=20
)

text_box.pack()

query = """
SELECT
customers.customer_name,
movies.movie_name,
bookings.seats,
bookings.total_price

FROM bookings

JOIN customers
ON bookings.customer_id =
customers.customer_id

JOIN movies
ON bookings.movie_id =
movies.movie_id
"""

cursor.execute(query)

records = cursor.fetchall()

for row in records:

    data = (
        f"Customer: {row[0]}"
        f" | Movie: {row[1]}"
        f" | Seats: {row[2]}"
        f" | Total Price: ₹{row[3]}\n"
    )

    text_box.insert(
        END,
        data
    )

window.mainloop()