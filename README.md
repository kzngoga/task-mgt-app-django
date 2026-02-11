# Task Management System

Task management web app with Projects and Tasks, REST API, dashboard charts, AJAX search, and email notifications.

## Features
- Projects & Tasks CRUD
- REST API (Django REST Framework)
- Dashboard analytics (Chart.js)
- AJAX task search and form submission
- Email notifications on task creation and completion

## Tech Stack
- Django 6
- Django REST Framework
- MySQL (AWS RDS)
- Chart.js + Bootstrap

## Setup
```bash
python -m venv env
source env/bin/activate
pip install django djangorestframework mysqlclient python-dotenv
```

## Run
```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Web: `http://localhost:8000/`  
API: `http://localhost:8000/api/`

## API Quick Example
```http
POST /api/tasks/
Content-Type: application/json

{
  "project": 1,
  "title": "Design homepage mockup",
  "description": "Create mockups",
  "assigned_to": "John Doe",
  "assigned_email": "john@example.com",
  "priority": "high",
  "status": "todo",
  "due_date": "2026-02-20"
}
```

## Notes
- Database is hosted on AWS RDS (MySQL).
- Email notifications use SMTP settings in `task_manager/settings.py`.

