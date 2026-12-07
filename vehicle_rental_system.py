
import sqlite3
import pandas as pd
import logging
import cProfile
import pstats

from api_integration import (
    fetch_vehicle_data,
    store_vehicle_data,
    export_json
)

# Logging configuration
logging.basicConfig(
    filename="vehicle_rental.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a",
    force=True
)


# Database connection
def connect_database():
    conn = sqlite3.connect("vehicle_rental.db")
    conn.execute("PRAGMA foreign_keys = ON")
    logging.info("Database connected successfully")
    return conn


# Create database tables
def create_tables(conn):
    conn.execute("""
    CREATE TABLE IF NOT EXISTS Vehicles (
        vehicle_id INTEGER PRIMARY KEY AUTOINCREMENT,
        brand TEXT NOT NULL,
        model TEXT NOT NULL,
        year INTEGER NOT NULL,
        daily_rate REAL NOT NULL CHECK(daily_rate > 0),
        status TEXT DEFAULT 'Available'
    )
    """)

    conn.execute("""
    CREATE TABLE IF NOT EXISTS Rentals (
        rental_id INTEGER PRIMARY KEY AUTOINCREMENT,
        vehicle_id INTEGER NOT NULL,
        customer_name TEXT NOT NULL,
        rental_date TEXT NOT NULL,
        rental_days INTEGER NOT NULL CHECK(rental_days > 0),
        total_cost REAL NOT NULL,
        rental_status TEXT DEFAULT 'Active',
        FOREIGN KEY(vehicle_id)
        REFERENCES Vehicles(vehicle_id)
    )
    """)

    conn.commit()
    logging.info("Database tables created successfully")


# Insert vehicle
def add_vehicle(conn, brand, model, year, daily_rate):
    with conn:
        cursor = conn.execute("""
        INSERT INTO Vehicles
        (brand, model, year, daily_rate)
        VALUES (?, ?, ?, ?)
        """, (brand, model, year, daily_rate))

    logging.info(f"Vehicle added: {brand} {model}")
    return cursor.lastrowid


# Update vehicle
def update_vehicle(conn, vehicle_id, daily_rate):
    with conn:
        conn.execute("""
        UPDATE Vehicles
        SET daily_rate = ?
        WHERE vehicle_id = ?
        """, (daily_rate, vehicle_id))

    logging.info(f"Vehicle {vehicle_id} updated")


# Delete vehicle
def delete_vehicle(conn, vehicle_id):
    with conn:
        conn.execute("""
        DELETE FROM Vehicles
        WHERE vehicle_id = ?
        """, (vehicle_id,))

    logging.info(f"Vehicle {vehicle_id} deleted")


# Calculate rental cost
def calculate_rental_cost(daily_rate, rental_days):
    try:
        daily_rate = float(daily_rate)

        if rental_days <= 0 or daily_rate <= 0:
            logging.warning("Invalid rental rate or duration")
            return None

        total_cost = daily_rate * rental_days

        logging.info(f"Rental cost: {total_cost} OMR")
        return total_cost

    except (ValueError, TypeError) as error:
        logging.error(f"Calculation failed: {error}")
        return None


# Book a vehicle
def book_vehicle(conn, vehicle_id, customer_name,
                 rental_date, rental_days):

    vehicle = conn.execute("""
    SELECT daily_rate, status FROM Vehicles
    WHERE vehicle_id = ?
    """, (vehicle_id,)).fetchone()

    if vehicle is None or vehicle[1] != "Available":
        logging.warning("Vehicle unavailable")
        return None

    total_cost = calculate_rental_cost(
        vehicle[0], rental_days
    )

    if total_cost is None:
        return None

    with conn:
        cursor = conn.execute("""
        INSERT INTO Rentals
        (vehicle_id, customer_name, rental_date,
        rental_days, total_cost)
        VALUES (?, ?, ?, ?, ?)
        """, (
            vehicle_id, customer_name, rental_date,
            rental_days, total_cost
        ))

        conn.execute("""
        UPDATE Vehicles SET status = 'Rented'
        WHERE vehicle_id = ?
        """, (vehicle_id,))

    logging.info("Rental booking completed successfully")
    return cursor.lastrowid


# Retrieve database records
def retrieve_data(conn):
    vehicles = pd.read_sql_query(
        "SELECT * FROM Vehicles", conn
    )

    rentals = pd.read_sql_query(
        "SELECT * FROM Rentals", conn
    )

    logging.info("Database records retrieved")
    return vehicles, rentals


# Logical SQL queries
def logical_queries(conn):
    query1 = pd.read_sql_query("""
    SELECT * FROM Vehicles
    WHERE status = 'Available'
    AND daily_rate <= 20
    """, conn)

    query2 = pd.read_sql_query("""
    SELECT * FROM Vehicles
    WHERE brand = 'Toyota'
    OR brand = 'Nissan'
    """, conn)

    logging.info("Logical SQL queries completed")
    return query1, query2


# CSV import and export
def csv_operations(conn):
    data = pd.read_sql_query("""
    SELECT brand, model, daily_rate
    FROM Vehicles
    """, conn)

    data.to_csv("vehicles.csv", index=False)

    imported_data = pd.read_csv("vehicles.csv")

    logging.info("CSV export and import completed")
    return imported_data


# API integration
def api_operations():
    try:
        data = fetch_vehicle_data()
        store_vehicle_data(data)
        export_json(data)

        logging.info("API integration completed")
        return True

    except Exception as error:
        logging.error(f"API integration failed: {error}")
        return False


# Main program
def main():
    conn = None

    try:
        logging.info("Vehicle Rental System started")

        conn = connect_database()
        create_tables(conn)

        # Add sample vehicles if the database is empty
        count = conn.execute(
            "SELECT COUNT(*) FROM Vehicles"
        ).fetchone()[0]

        if count == 0:
            add_vehicle(conn, "Toyota", "Camry", 2025, 17)
            add_vehicle(conn, "Nissan", "Sunny", 2024, 10)
            add_vehicle(conn, "Toyota", "Land Cruiser", 2025, 35)
            add_vehicle(conn, "Hyundai", "Tucson", 2024, 20)
            add_vehicle(conn, "Kia", "Sportage", 2025, 18)

        # Test insert, update and delete
        test_id = add_vehicle(
            conn, "BMW", "X5", 2025, 45
        )

        update_vehicle(conn, test_id, 40)
        delete_vehicle(conn, test_id)

        # Test rental booking if no rentals exist
        rental_count = conn.execute(
            "SELECT COUNT(*) FROM Rentals"
        ).fetchone()[0]

        if rental_count == 0:
            vehicle = conn.execute("""
            SELECT vehicle_id FROM Vehicles
            WHERE status = 'Available'
            LIMIT 1
            """).fetchone()

            if vehicle:
                book_vehicle(
                    conn, vehicle[0], "Ahmed",
                    "2026-12-07", 3
                )

        retrieve_data(conn)
        logical_queries(conn)
        csv_operations(conn)

        # Test warning and error handling
        calculate_rental_cost(17, 0)
        calculate_rental_cost("invalid", 3)

        api_success = api_operations()

        if api_success:
            logging.info("System completed successfully")
        else:
            logging.warning("System completed with API failure")

    except Exception as error:
        logging.exception(f"System error: {error}")

    finally:
        if conn is not None:
            conn.close()
            logging.info("Database connection closed")


# Performance profiling
if __name__ == "__main__":
    profiler = cProfile.Profile()

    profiler.runcall(main)

    with open("profiling_report.txt", "w") as file:
        stats = pstats.Stats(profiler, stream=file)
        stats.sort_stats("cumulative")
        stats.print_stats()

    logging.info("Performance profiling completed")
