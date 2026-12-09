# Indian Hill Station Tourism Management System

A menu-driven Python and MySQL console application for managing hill station tourism: hill stations, packages, hotels, vehicles, customers and bookings, plus summary reports.

## Features

- Hill station management (view all, search by state)
- Package management (view all, search by ID)
- Hotel / resort and vehicle listings
- Customer management (register, display, update, delete)
- Booking management (create a trip booking, display, update status, delete)
- Tourism reports (stations per state, average/max/min package price, total bookings and amount)

## Requirements

- Python 3.8+
- MySQL Server
- Packages in `requirements.txt`

## Setup

1. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Create the `hill_station_tourism` database and required tables in MySQL.

3. Copy `.env.example` to `.env` and enter your MySQL credentials:

   ```env
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=your_mysql_password_here
   DB_NAME=hill_station_tourism
   ```

4. Run the program:

   ```bash
   python hill_station_tourism.py
   ```

## Tech stack

Python, MySQL, `mysql-connector-python`, `python-dotenv`
