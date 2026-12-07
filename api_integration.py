
import requests
import sqlite3
import json

def fetch_vehicle_data():
    url = "https://vpic.nhtsa.dot.gov/api/vehicles/GetModelsForMakeYear/make/toyota/modelyear/2025?format=json"

    response = requests.get(url, timeout=30)
    response.raise_for_status()

    return response.json()


def store_vehicle_data(data):
    conn = sqlite3.connect("vehicle_rental.db")

    try:
        cursor = conn.cursor()

        cursor.execute("""
        CREATE TABLE IF NOT EXISTS API_Vehicles (
            model_id INTEGER PRIMARY KEY,
            make_name TEXT NOT NULL,
            model_name TEXT NOT NULL
        )
        """)

        for vehicle in data["Results"]:
            cursor.execute("""
            INSERT OR IGNORE INTO API_Vehicles
            (model_id, make_name, model_name)
            VALUES (?, ?, ?)
            """, (
                vehicle["Model_ID"],
                vehicle["Make_Name"],
                vehicle["Model_Name"]
            ))

        conn.commit()

    finally:
        conn.close()


def export_json(data):
    with open("output.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


if __name__ == "__main__":
    data = fetch_vehicle_data()
    store_vehicle_data(data)
    export_json(data)

    print("API integration completed successfully")
