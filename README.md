# Hotel Room Booking Management System

A room booking and management system featuring a Python + SQLite backend (`hotel_booking.py`, `schema.sql`) and an interactive web dashboard (`index.html`).

## Features
- **Dashboard Overview:** Live cards for Total Rooms, Available Now, Occupied Rooms (with occupancy bar), and Total Revenue.
- **Smart Room Filters:** Filter rooms by **Status** (`All`, `Available`, `Occupied`), **Room Type** (`Single`, `Double`, `Deluxe`, `Suite`), and real-time search.
- **Booking & Double-Booking Prevention:** Automatically calculates total bill and prevents booking rooms that are already occupied.
- **Bookings & Check-Out:** Filter bookings by `Active` or `Completed` and check out guests to make rooms available again.

## How to Run
### Option 1: Interactive Dashboard (Browser / GitHub Pages)
Open `index.html` in VS Code with **Live Server** (or visit the GitHub Pages link).

### Option 2: Python + SQLite Console App
Make sure Python 3 is installed, then run:
```bash
python hotel_booking.py
```

## Database Schema (`schema.sql`)
- `Rooms` — room details, price per night, and availability status
- `Guests` — guest name and phone number
- `Bookings` — room and guest bookings with dates, nights, total amount, and status
