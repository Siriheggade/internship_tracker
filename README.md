# Internship Application Tracker

A Python-based command-line application designed to help
students manage and track their internship applications.

## Features

- Add, view, search, update and delete applications
- Case-insensitive company search
- Automatic unique ID generation
- Application status statistics
- Persistent JSON storage
- Input validation and exception handling
- 15 automated tests using pytest

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- JSON
- Pytest
- Git and GitHub

## Project Structure

- application.py - Application data model
- tracker.py - Application management logic
- storage.py - JSON storage and retrieval
- main.py - Command-line interface
- test_tracker.py - Automated testing
- requirements.txt - Project dependencies

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

## Running Tests

```bash
python -m pytest -v
```

## Future Improvements

- SQLite database integration
- REST API using FastAPI
- Web-based dashboard
- Advanced filtering and analytics
- Application deadline tracking