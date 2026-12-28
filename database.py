# database.py - saves data using SQLite (comes with Python)
import sqlite3


def run(sql, values=()):
    # 1. open the database file
    connection = sqlite3.connect("intellimind.db")
    # 2. this lets us write row["email"]
    connection.row_factory = sqlite3.Row
    # 3. run the query. each ? is replaced by one value (safe from SQL injection)
    cursor = connection.execute(sql, values)
    rows = cursor.fetchall()
    # 4. save and close
    connection.commit()
    connection.close()
    return rows


def create_tables():
    run("""CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY, email TEXT UNIQUE, password TEXT, token TEXT)""")

    run("""CREATE TABLE IF NOT EXISTS progress (
        user_id INTEGER, lesson_key TEXT, UNIQUE (user_id, lesson_key))""")

    run("""CREATE TABLE IF NOT EXISTS experiments (
        user_id INTEGER, name TEXT, result TEXT)""")
