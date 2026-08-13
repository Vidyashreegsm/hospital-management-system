import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vidya@123",
    database="hospital_db"
)

cursor = conn.cursor(dictionary=True)
