from database import get_db_connection

def register_driver(name, phone):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO drivers (name, phone) VALUES (?, ?)", (name, phone))
    conn.commit()
    conn.close()
    print("Driver registered successfully!")

def view_drivers():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM drivers")
    for row in cursor.fetchall():
        print(row)
    conn.close()
