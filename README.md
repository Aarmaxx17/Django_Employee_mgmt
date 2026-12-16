# Employee Management Project

A Django employee management application with a server-rendered web interface and a REST API. It supports creating, listing, updating, and deleting employee records.

## Features

- Employee CRUD operations through a Django web interface
- Django REST Framework API for employee data
- Employee fields for first name, last name, email, department, and salary
- Django admin and automated test suite

## Technology Stack

- Python
- Django
- Django REST Framework
- MySQL
- HTML templates

## Project Structure

```text
employee_project/
|-- manage.py
|-- employee_project/
|   |-- settings.py
|   `-- urls.py
`-- employees/
    |-- models.py
    |-- views.py
    |-- forms.py
    |-- urls.py
    |-- api_views.py
    |-- api_urls.py
    |-- serializer.py
    `-- templates/
```

## Prerequisites

- Python 3.12 or newer
- MySQL Server
- A MySQL database named `employeedb`

## Installation

From the repository root:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install django djangorestframework mysqlclient
cd employee_project
```

Create the MySQL database:

```sql
CREATE DATABASE employeedb;
```

The database connection is configured in `employee_project/settings.py`. Update `NAME`, `USER`, `PASSWORD`, `HOST`, and `PORT` if they differ from your local MySQL setup.

Apply migrations:

```powershell
python manage.py migrate
```

Optionally, create an admin account:

```powershell
python manage.py createsuperuser
```

## Running the Application

```powershell
python manage.py runserver
```

Open `http://127.0.0.1:8000/employee/`.

Available web routes:

- `/employee/` - employee list
- `/employee/add/` - add an employee
- `/employee/edit/<id>/` - edit an employee
- `/employee/delete/<id>/` - delete an employee
- `/admin/` - Django administration

## REST API

The REST API is available under `/api/`.

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/api/employees/` | List employees |
| `POST` | `/api/employees/` | Create an employee |
| `GET` | `/api/employees/<id>/` | Retrieve an employee |
| `PUT` | `/api/employees/<id>/` | Replace an employee |
| `PATCH` | `/api/employees/<id>/` | Update an employee |
| `DELETE` | `/api/employees/<id>/` | Delete an employee |

Example request body:

```json
{
  "first_name": "Aryan",
  "last_name": "Rulekar",
  "email": "aryan@example.com",
  "department": "IT",
  "salary": "50000.00"
}
```

## Running Tests

```powershell
python manage.py test
```
