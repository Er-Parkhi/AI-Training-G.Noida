# Employee and Department Management System

## Setup
1. Make sure MySQL is running.
2. Create the database: `CREATE DATABASE employee_management_api_db;`
3. Create a virtual environment: `python -m venv .venv`
4. Activate it in PowerShell: `.\.venv\Scripts\Activate.ps1`
5. Install the packages: `python -m pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and enter your MySQL password in `DB_PASSWORD`.
7. Start the project: `python -m uvicorn main:app --reload`
8. Open `http://127.0.0.1:8000/docs` to try the API.

The `.env` file contains your local database settings, and `.venv` contains the project's installed packages. Neither is included in Git.
The tables are created automatically when the project starts.
Application log messages are saved to `logs/app.log`.

To add a department in Swagger, open `POST /departments`, select **Try it out**, and submit a valid body such as:

```json
{
  "department_name": "Sales",
  "description": "Sales department",
  "status": "Active"
}
```

A successful request returns `201 Created`. Use `GET /departments` to check the saved data. In MySQL Workbench, refresh the schema and run `SELECT * FROM employee_management_api_db.departments;`.

## API routes

- `POST /departments` - add a department
- `GET /departments` - list departments
- `GET /departments/{department_id}` - get one department
- `PUT /departments/{department_id}` - update a department
- `DELETE /departments/{department_id}` - delete a department
- `GET /departments/{department_id}/summary` - show salary totals
- `POST /employees` - add an employee
- `GET /employees` - list employees
- `GET /employees/{employee_id}` - get one employee
- `PUT /employees/{employee_id}` - update an employee
- `DELETE /employees/{employee_id}` - delete an employee
- `GET /employees/search` - find employees by salary range
- `GET /employees/filter` - find employees by department and status
- `GET /employees/top` - list employees with the highest salaries
