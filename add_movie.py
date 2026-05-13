from tkinter import *
from tkinter import messagebox
from db import conn, cursor

def save_movie():

    name = movie_name.get()
    genre_value = genre.get()
    timing = show_time.get()
    price = ticket_price.get()

    query = """
    INSERT INTO movies
    (movie_name, genre, show_time, ticket_price)
    VALUES (%s, %s, %s, %s)
    """

    values = (
        name,
        genre_value,
        timing,
        price
    )

    cursor.execute(query, values)
    conn.commit()

    messagebox.showinfo(
        "Success",
        "Movie Added Successfully"
    )

window = Tk()

window.title("Add Movie")
window.geometry("400x400")

Label(window, text="Movie Name").pack()
movie_name = Entry(window)
movie_name.pack()

Label(window, text="Genre").pack()
genre = Entry(window)
genre.pack()

Label(window, text="Show Time").pack()
show_time = Entry(window)
show_time.pack()

Label(window, text="Ticket Price").pack()
ticket_price = Entry(window)
ticket_price.pack()

Button(
    window,
    text="Add Movie",
    command=save_movie
).pack(pady=20)

window.mainloop()