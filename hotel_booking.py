import sqlite3
from datetime import datetime

DB_NAME = "hotel_booking.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def setup_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Rooms (
            room_id INTEGER PRIMARY KEY,
            room_number TEXT UNIQUE NOT NULL,
            room_type TEXT NOT NULL,
            price_per_night REAL NOT NULL,
            status TEXT NOT NULL DEFAULT 'Available'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Guests (
            guest_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            phone TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS Bookings (
            booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            room_id INTEGER NOT NULL,
            guest_id INTEGER NOT NULL,
            check_in_date TEXT NOT NULL,
            check_out_date TEXT,
            nights INTEGER DEFAULT 1,
            total_amount REAL DEFAULT 0,
            booking_status TEXT NOT NULL DEFAULT 'Active',
            FOREIGN KEY (room_id) REFERENCES Rooms(room_id),
            FOREIGN KEY (guest_id) REFERENCES Guests(guest_id)
        )
    """)

    sample_rooms = [
        (1, "101", "Single", 1200, "Available"),
        (2, "102", "Single", 1200, "Available"),
        (3, "201", "Double", 2000, "Available"),
        (4, "202", "Double", 2000, "Available"),
        (5, "301", "Deluxe", 3500, "Available"),
        (6, "302", "Suite", 5000, "Available"),
    ]
    cursor.executemany(
        "INSERT OR IGNORE INTO Rooms (room_id, room_number, room_type, price_per_night, status) VALUES (?, ?, ?, ?, ?)",
        sample_rooms,
    )

    conn.commit()
    conn.close()


def view_rooms(only_available=False):
    conn = get_connection()
    cursor = conn.cursor()

    if only_available:
        cursor.execute("SELECT room_number, room_type, price_per_night, status FROM Rooms WHERE status = 'Available'")
        print("\n--- Available Rooms ---")
    else:
        cursor.execute("SELECT room_number, room_type, price_per_night, status FROM Rooms")
        print("\n--- All Rooms ---")

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        print("No rooms found.")
        return

    print(f"{'Room':<8} {'Type':<10} {'Price/Night':<14} {'Status'}")
    print("-" * 46)
    for room_number, room_type, price, status in rows:
        print(f"{room_number:<8} {room_type:<10} Rs.{price:<11.0f} {status}")


def book_room():
    view_rooms(only_available=True)
    room_number = input("\nEnter room number to book (e.g., 101): ").strip()

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT room_id, price_per_night, status FROM Rooms WHERE room_number = ?", (room_number,))
    room = cursor.fetchone()

    if not room:
        print("Error: Room number does not exist.")
        conn.close()
        return

    room_id, price, status = room
    if status != "Available":
        print(f"Sorry, Room {room_number} is already occupied.")
        conn.close()
        return

    guest_name = input("Enter guest name: ").strip()
    guest_phone = input("Enter guest phone number: ").strip()
    nights_input = input("Enter number of nights: ").strip()

    if not guest_name or not guest_phone:
        print("Error: Guest name and phone number are required.")
        conn.close()
        return

    if not nights_input.isdigit() or int(nights_input) <= 0:
        print("Error: Number of nights must be a positive number.")
        conn.close()
        return

    nights = int(nights_input)
    total_amount = price * nights
    check_in_date = datetime.now().strftime("%Y-%m-%d %H:%M")

    cursor.execute("INSERT INTO Guests (name, phone) VALUES (?, ?)", (guest_name, guest_phone))
    guest_id = cursor.lastrowid

    cursor.execute(
        """
        INSERT INTO Bookings (room_id, guest_id, check_in_date, nights, total_amount, booking_status)
        VALUES (?, ?, ?, ?, ?, 'Active')
        """,
        (room_id, guest_id, check_in_date, nights, total_amount),
    )
    booking_id = cursor.lastrowid

    cursor.execute("UPDATE Rooms SET status = 'Occupied' WHERE room_id = ?", (room_id,))

    conn.commit()
    conn.close()

    print(f"\nBooking Confirmed!")
    print(f"Booking ID  : {booking_id}")
    print(f"Guest       : {guest_name}")
    print(f"Room        : {room_number}")
    print(f"Nights      : {nights}")
    print(f"Total Amount: Rs.{total_amount:.0f}")


def view_active_bookings():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT b.booking_id, r.room_number, g.name, g.phone, b.nights, b.total_amount, b.check_in_date
        FROM Bookings b
        JOIN Rooms r ON b.room_id = r.room_id
        JOIN Guests g ON b.guest_id = g.guest_id
        WHERE b.booking_status = 'Active'
    """)
    rows = cursor.fetchall()
    conn.close()

    print("\n--- Active Bookings ---")
    if not rows:
        print("No active bookings right now.")
        return

    print(f"{'ID':<5} {'Room':<7} {'Guest':<18} {'Phone':<14} {'Nights':<8} {'Total'}")
    print("-" * 68)
    for b_id, room_no, name, phone, nights, total, _ in rows:
        print(f"{b_id:<5} {room_no:<7} {name:<18} {phone:<14} {nights:<8} Rs.{total:.0f}")


def checkout_room():
    view_active_bookings()
    booking_input = input("\nEnter Booking ID to check out: ").strip()

    if not booking_input.isdigit():
        print("Error: Please enter a valid Booking ID.")
        return

    booking_id = int(booking_input)
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT b.room_id, r.room_number, g.name, b.total_amount, b.booking_status
        FROM Bookings b
        JOIN Rooms r ON b.room_id = r.room_id
        JOIN Guests g ON b.guest_id = g.guest_id
        WHERE b.booking_id = ?
        """,
        (booking_id,),
    )
    record = cursor.fetchone()

    if not record:
        print("Error: Booking ID not found.")
        conn.close()
        return

    room_id, room_number, guest_name, total_amount, booking_status = record
    if booking_status != "Active":
        print("This booking is already checked out.")
        conn.close()
        return

    check_out_date = datetime.now().strftime("%Y-%m-%d %H:%M")

    cursor.execute(
        "UPDATE Bookings SET booking_status = 'Completed', check_out_date = ? WHERE booking_id = ?",
        (check_out_date, booking_id),
    )
    cursor.execute("UPDATE Rooms SET status = 'Available' WHERE room_id = ?", (room_id,))

    conn.commit()
    conn.close()

    print(f"\nCheck-out complete for {guest_name} (Room {room_number}).")
    print(f"Final Bill: Rs.{total_amount:.0f}")
    print(f"Room {room_number} is now Available.")


def main():
    setup_database()
    while True:
        print("\n=== Hotel Room Booking Management System ===")
        print("1. View All Rooms")
        print("2. View Available Rooms")
        print("3. Book a Room")
        print("4. View Active Bookings")
        print("5. Check Out")
        print("6. Exit")

        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            view_rooms(only_available=False)
        elif choice == "2":
            view_rooms(only_available=True)
        elif choice == "3":
            book_room()
        elif choice == "4":
            view_active_bookings()
        elif choice == "5":
            checkout_room()
        elif choice == "6":
            print("Exiting Hotel Room Booking Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
