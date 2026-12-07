# Vehicle Rental Management System

## Project Description

The Vehicle Rental Management System is a Python-based application designed to manage vehicle records, customer rentals, rental costs and vehicle availability using an SQLite database.

## System Features

- Create and manage SQLite database tables.
- Insert, update, delete and retrieve records.
- Calculate vehicle rental costs.
- Filter records using AND and OR operators.
- Import and export CSV files.
- Retrieve vehicle information using a public API.
- Store API data in SQLite and JSON format.
- Implement debugging and exception handling.
- Record INFO, WARNING and ERROR messages.
- Analyse program performance using profiling.

## Required Libraries

- pandas
- requests
- sqlite3
- logging
- json
- cProfile

## How to Run the System

1. Clone or download the GitHub repository.
2. Install Python.
3. Install the required external libraries:

   pip install pandas requests

4. Open the project folder.
5. Run the following command:

   python vehicle_rental_system.py

## Project Files

| File | Description |
|---|---|
| Vehicle_Rental_Management_System.ipynb | Project development notebook |
| vehicle_rental_system.py | Final Python application |
| vehicle_rental.db | SQLite database |
| vehicles.csv | Exported vehicle records |
| api_integration.py | Public API integration |
| output.json | Retrieved API data |
| debugging_version.py | Version containing intentional bugs |
| debugging_report.md | Explanation of bugs and corrections |
| vehicle_rental.log | System logging records |
| profiling_report.txt | Performance profiling results |
| git_setup.txt | Git setup and workflow documentation |
| README.md | Project documentation |

## Public API

The project uses the NHTSA Vehicle Product Information Catalog (vPIC) API to retrieve vehicle model information.

## Git Workflow

The project uses Git and GitHub for version control.

The following branches were created:

- main
- feature/database
- feature/API
- feature/logging

Meaningful commit messages were used to document project development, bug fixes and improvements.

## Git Branches Screenshot

![Git Branches](screenshots/branches.png)

## Git Commits Screenshot

![Git Commits](screenshots/commits.png)

## Developer

Khadija Alaufi

College of Banking and Financial Studies (CBFS)

Module: Advanced Programming (DTSC2207)
