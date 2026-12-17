-- Hotel Room Booking Management System Database Schema

CREATE TABLE IF NOT EXISTS Rooms (
    room_id INTEGER PRIMARY KEY,
    room_number TEXT UNIQUE NOT NULL,
    room_type TEXT NOT NULL,
    price_per_night REAL NOT NULL,
    status TEXT NOT NULL DEFAULT 'Available'
);

CREATE TABLE IF NOT EXISTS Guests (
    guest_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    phone TEXT NOT NULL
);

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
);

-- Sample Rooms
INSERT OR IGNORE INTO Rooms (room_id, room_number, room_type, price_per_night, status) VALUES
(1, '101', 'Single', 1200, 'Available'),
(2, '102', 'Single', 1200, 'Available'),
(3, '201', 'Double', 2000, 'Available'),
(4, '202', 'Double', 2000, 'Available'),
(5, '301', 'Deluxe', 3500, 'Available'),
(6, '302', 'Suite', 5000, 'Available');
