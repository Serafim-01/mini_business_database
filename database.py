import sqlite3

DB_NAME = "business.db"

def get_connection():
    connection = sqlite3.connect(DB_NAME)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection

def create_tables():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DROP TABLE IF EXISTS orders")
    cursor.execute("DROP TABLE IF EXISTS products")
    cursor.execute("DROP TABLE IF EXISTS customers")
    cursor.execute("DROP TABLE IF EXISTS categories")

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price REAL NOT NULL CHECK(price > 0),
        quantity INTEGER NOT NULL CHECK(quantity >= 0),
        category_id INTEGER REFERENCES categories(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER REFERENCES customers(id),
        total REAL NOT NULL
    )
    """)

    connection.commit()
    connection.close()

def add_category(name):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO categories (name) VALUES (?)", (name,))
    connection.commit()
    connection.close()

def add_product(name, price, quantity, category_id):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO products (name, price, quantity, category_id) VALUES (?, ?, ?, ?)", 
        (name, price, quantity, category_id)
    )
    connection.commit()
    connection.close()

def add_customer(name, email):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO customers (name, email) VALUES (?, ?)", (name, email))
    connection.commit()
    connection.close()

def add_order(customer_id, total):
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("INSERT INTO orders (customer_id, total) VALUES (?, ?)", (customer_id, total))
    connection.commit()
    connection.close()

def get_products_with_categories():
    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        SELECT products.name, products.price, categories.name 
        FROM products 
        LEFT JOIN categories ON products.category_id = categories.id
    """)
    result = cursor.fetchall()
    connection.close()
    return result