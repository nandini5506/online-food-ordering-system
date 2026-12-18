<<<<<<< HEAD
import sqlite3

def connect_db():
    connection = sqlite3.connect("food.db")
    return connection


def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            table_number TEXT,
            food_name TEXT,
            quantity INTEGER,
            price INTEGER,
            total INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_order(table, food, quantity, price):
    connection = connect_db()
    cursor = connection.cursor()

    total = quantity * price

    cursor.execute("""
        INSERT INTO orders
        (table_number, food_name, quantity, price, total)
        VALUES (?, ?, ?, ?, ?)
    """, (table, food, quantity, price, total))

    connection.commit()
    connection.close()
=======
import sqlite3

def connect_db():
    connection = sqlite3.connect("food.db")
    return connection


def create_table():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            table_number TEXT,
            food_name TEXT,
            quantity INTEGER,
            price INTEGER,
            total INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_order(table, food, quantity, price):
    connection = connect_db()
    cursor = connection.cursor()

    total = quantity * price

    cursor.execute("""
        INSERT INTO orders
        (table_number, food_name, quantity, price, total)
        VALUES (?, ?, ?, ?, ?)
    """, (table, food, quantity, price, total))

    connection.commit()
    connection.close()
>>>>>>> 422af8367034d12af9d002a44a9aa1fe52bbe9b9
