# Internship Application Tracker

A Python-based command-line application for managing
internship applications using SQLite for persistent storage.

## Features

- Add, view, search, update and delete applications.
- Case-insensitive company search.
- Support for multiple applications at the same company.
- Automatically generated unique application IDs.
- Application status statistics.
- Input validation and exception handling.
- Persistent SQLite database storage.
- 15 automated tests using pytest.

## Tech Stack

- Python
- SQLite
- Object-Oriented Programming (OOP)
- Pytest
- Git and GitHub

## Project Structure

```text
internship_tracker/
├── application.py
├── tracker.py
├── database.py
├── main.py
├── test_tracker.py
├── schema.sql
├── queries.sql
├── requirements.txt
├── README.md
└── .gitignore
```


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Siriheggade/internship_tracker.git
cd internship_tracker
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

The SQLite database is automatically initialized when
the application starts.

## Running Automated Tests

```bash
python -m pytest test_tracker.py -v
```

## Version History

### Version 1.0

- Object-oriented command-line application.
- JSON-based persistent storage.
- Automated unit testing.

### Version 2.0

- SQLite database integration.
- Parameterized SQL queries.
- Automatic ID generation.
- Isolated database testing.
- Improved separation of concerns.

## Future Improvements

- REST API using FastAPI.
- Web-based dashboard.
- Advanced filtering and sorting.
- Application deadlines and reminders.
- Application analytics and visualization.
- User authentication.