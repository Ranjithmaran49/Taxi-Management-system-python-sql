from database import get_db_connection

def book_ride(customer_id, taxi_id, driver_id, pickup, dropoff):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO rides (customer_id, taxi_id, driver_id, pickup, dropoff) VALUES (?, ?, ?, ?, ?)",
                   (customer_id, taxi_id, driver_id, pickup, dropoff))
    cursor.execute("UPDATE taxis SET status='On Ride' WHERE taxi_id=?", (taxi_id,))
    conn.commit()
    conn.close()
    print("Ride booked successfully!")

def complete_ride(ride_id, amount):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE rides SET status='Completed' WHERE ride_id=?", (ride_id,))
    cursor.execute("INSERT INTO payments (ride_id, amount) VALUES (?, ?)", (ride_id, amount))
    conn.commit()
    conn.close()
    print("Ride completed and payment recorded!")

def view_rides():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM rides")
    for row in cursor.fetchall():
        print(row)
    conn.close()

