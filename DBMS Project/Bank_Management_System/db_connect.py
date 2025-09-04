import mysql.connector

def connect():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  # Assuming default password is empty for MySQL in XAMPP
        database="bank_db"  # Name of the database you created
    )
