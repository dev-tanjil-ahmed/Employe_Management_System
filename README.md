Employee Management System (EMS)

A web-based Employee Management System built with Python and Django to simplify employee information and department management.

Overview

Employee Management System (EMS) is designed to manage employee records efficiently. It provides an organized platform to store, update, view, and manage employee information.

Features

Employee Management (Create, Read, Update, Delete)

Department Management

Employee Search Functionality

Employee Filtering

Employee Profile Management

Responsive User Interface

Dashboard Overview

Technologies Used

Backend: Python, Django

Frontend: HTML5, CSS3, Bootstrap 5

Database: SQLite

Icons: Font Awesome

Project Structure

Employee_Management_System/
│
├── employee/
├── department/
├── templates/
├── static/
├── media/
├── db.sqlite3
├── manage.py
└── requirements.txt

Installation & Setup

1. Clone the repository

git clone YOUR_REPOSITORY_URL

2. Navigate to the project directory

cd Employee_Management_System

3. Create a virtual environment

python -m venv venv

4. Activate the virtual environment

Windows:

venv\Scripts\activate

5. Install dependencies

pip install -r requirements.txt

6. Apply migrations

python manage.py migrate

7. Run the development server

python manage.py runserver

Open your browser and visit:

http://127.0.0.1:8000/

Future Improvements

Employee Attendance Management

Salary Management

Authentication System

Employee Reports

Export Employee Data

Developer

Tanjil Ahmed

Junior Web Developer

License

This project is developed for educational and learning purposes.
