
Live Demo: https://charlasaiprasad.github.io/hotel-room-booking-system/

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

## Dashboard Overview

<img width="1897" height="875" alt="Screenshot 2026-12-17 160127" src="https://github.com/user-attachments/assets/16cc6f53-2d56-4c8c-9247-527af0f3de5e" />


## Status Filter Overview

<img width="1917" height="862" alt="Screenshot 2026-12-17 155832" src="https://github.com/user-attachments/assets/8c51a775-f48b-4f1a-aac8-a8e732e6d328" />


