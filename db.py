import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="mtarizz1031",
    port=3307,
    database="movie_booking"
)

cursor = conn.cursor()

print("Database Connected Successfully")