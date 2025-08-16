from database import get_db_connection

def register_taxi(model, plate_no):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO taxis (model, plate_no) VALUES (?, ?)", (model, plate_no))
    conn.commit()
    conn.close()
    print("Taxi registered successfully!")

def view_taxis():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM taxis")
    for row in cursor.fetchall():
        print(row)
    conn.close()

