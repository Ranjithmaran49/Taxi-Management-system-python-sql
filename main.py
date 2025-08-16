import sqlite3


conn = sqlite3.connect("taxi_system.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS Driver (
    driver_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    license_no TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Taxi (
    taxi_id INTEGER PRIMARY KEY AUTOINCREMENT,
    model TEXT,
    plate_no TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Customer (
    customer_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS Ride (
    ride_id INTEGER PRIMARY KEY AUTOINCREMENT,
    customer_id INTEGER,
    driver_id INTEGER,
    taxi_id INTEGER,
    status TEXT,
    FOREIGN KEY(customer_id) REFERENCES Customer(customer_id),
    FOREIGN KEY(driver_id) REFERENCES Driver(driver_id),
    FOREIGN KEY(taxi_id) REFERENCES Taxi(taxi_id)
)
""")

conn.commit()



def register_driver():
    name = input("Enter driver name: ")
    license_no = input("Enter license number: ")
    cursor.execute("INSERT INTO Driver (name, license_no) VALUES (?, ?)", (name, license_no))
    conn.commit()
    print("Driver registered successfully!")


def register_taxi():
    model = input("Enter taxi model: ")
    plate_no = input("Enter plate number: ")
    cursor.execute("INSERT INTO Taxi (model, plate_no) VALUES (?, ?)", (model, plate_no))
    conn.commit()
    print("Taxi registered successfully!")


def register_customer():
    name = input("Enter customer name: ")
    phone = input("Enter phone number: ")
    cursor.execute("INSERT INTO Customer (name, phone) VALUES (?, ?)", (name, phone))
    conn.commit()
    print("Customer registered successfully!")


def book_ride():
    customer_id = input("Enter customer ID: ")
    driver_id = input("Enter driver ID: ")
    taxi_id = input("Enter taxi ID: ")
    cursor.execute("INSERT INTO Ride (customer_id, driver_id, taxi_id, status) VALUES (?, ?, ?, ?)",
                   (customer_id, driver_id, taxi_id, "Ongoing"))
    conn.commit()
    print("Ride booked successfully!")


def complete_ride():
    ride_id = input("Enter Ride ID to complete: ")
    cursor.execute("UPDATE Ride SET status = ? WHERE ride_id = ?", ("Completed", ride_id))
    conn.commit()
    print("Ride marked as Completed!")


# Menu
def main():
    while True:
        print("\n--- Taxi Management System ---")
        print("1. Register Driver")
        print("2. Register Taxi")
        print("3. Register Customer")
        print("4. Book Ride")
        print("5. Complete Ride")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register_driver()
        elif choice == "2":
            register_taxi()
        elif choice == "3":
            register_customer()
        elif choice == "4":
            book_ride()
        elif choice == "5":
            complete_ride()
        elif choice == "0":
            break
        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()



