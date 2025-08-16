import sqlite3

def get_db_connection():
    conn = sqlite3.connect("taxi.db")
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS drivers (
        driver_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL
    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS taxis (
        taxi_id INTEGER PRIMARY KEY AUTOINCREMENT,
        model TEXT NOT NULL,
        plate_no TEXT UNIQUE NOT NULL,
        status TEXT DEFAULT 'Available'
    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        phone TEXT NOT NULL
    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS rides (
        ride_id INTEGER PRIMARY KEY AUTOINCREMENT,
        customer_id INTEGER,
        taxi_id INTEGER,
        driver_id INTEGER,
        pickup TEXT NOT NULL,
        dropoff TEXT NOT NULL,
        status TEXT DEFAULT 'Ongoing',
        FOREIGN KEY(customer_id) REFERENCES customers(customer_id),
        FOREIGN KEY(taxi_id) REFERENCES taxis(taxi_id),
        FOREIGN KEY(driver_id) REFERENCES drivers(driver_id)
    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS payments (
        payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
        ride_id INTEGER,
        amount REAL,
        date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY(ride_id) REFERENCES rides(ride_id)
    )
    """)

    conn.commit()
    conn.close()

