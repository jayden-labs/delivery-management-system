# Delivery Management System

A command-line application built with Python that helps manage delivery records, track delivery statuses, and generate basic business reports.

## Features

- **Register Deliveries:** Add new delivery records containing client information, package descriptions, addresses, delivery fees, and statuses.
- **Display Deliveries:** View all registered deliveries.
- **Search Deliveries:** Find delivery records using a client's name.
- **Update Delivery Status:** Change a delivery's status.
- **Delete Deliveries:** Remove delivery records.
- **Generate Reports:** View delivery statistics, including total deliveries, total delivery fees, delivery statuses, and unique addresses.

## Technologies Used

- Python
- Functions and Modules
- Lists and Dictionaries
- Exception Handling
- Basic Data Processing

## Project Structure

```text
Delivery Management System/
├── main.py
├── deliveries.py
├── reports.py
├── data.py
└── README.md
```

## How to Run

1. Make sure Python is installed.
2. Open the project folder in your terminal.
3. Run the application:

```bash
python main.py
```

## How It Works

The application uses a menu-driven interface that allows users to manage delivery records through different operations.

The code is separated into modules to keep the application organized:

- `main.py` — Runs the application and handles the main menu.
- `deliveries.py` — Contains delivery registration, display, search, update, and deletion functions.
- `reports.py` — Generates delivery reports.
- `data.py` — Stores the shared delivery records and available statuses.

## Future Improvements

- Add persistent storage so delivery records remain available after restarting the application.
- Improve input validation.
- Add unique delivery IDs.
- Search using additional customer information.

---

**Project Status:** Completed beginner-level project.