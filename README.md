# HRMS Lite - Human Resources Management System

A lightweight, production-ready HRMS built with Flask and SQLAlchemy. This application allows HR staff to manage employee records and track daily attendance through a clean, responsive web interface.

## Features
- **Employee Management**: Create, view, and delete employee records.
- **Attendance Tracking**: Efficiently log daily attendance (Present/Absent).
- **Validation**: Automatic checks for unique Employee IDs and valid email formats.
- **Instant Feedback**: Bootstrap-styled flash notifications for all actions.
- **Data Persistence**: Uses SQLite database for seamless operation without additional setup.

## Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

## Installation

1.  **Clone or extract the project files** into a directory of your choice.

2.  **Create a virtual environment (optional but recommended)**:
    python -m venv venv

3.  **Activate the virtual environment**:
    - Windows: `venv\Scripts\activate`
    - macOS/Linux: `source venv/bin/activate`

4.  **Install dependencies**:
    pip install -r requirements.txt

## Running the Application

1.  **Start the Flask server**:
    python app.py

2.  **Access the application**:
    Open your browser and navigate to `http://127.0.0.1:5000`

The database (`hrms.db`) will be automatically created in the root directory upon the first launch.

## Project Structure
- `app.py`: Main controller handling routes and application logic.
- `models.py`: Database schema definitions for Employee and Attendance.
- `templates/`: Jinja2 HTML templates for the UI.
- `static/`: CSS styles and front-end assets.
- `tests/`: Automated test suite for validating core functionality.

## Continuous Testing
To run the included test suite, ensure `pytest` is installed and run:
    pytest tests/test_app.py

## Troubleshooting
- **Database Errors**: If you encounter schema errors after modifying code, delete `instance/hrms.db` and restart the app to regenerate the database.
- **Port Busy**: If port 5000 is occupied, you can run `python app.py` and it will attempt to notify you, or change the port in `app.py` using `app.run(port=5001)`.
