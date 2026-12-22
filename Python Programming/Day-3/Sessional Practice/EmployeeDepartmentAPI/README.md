# Employee Department Management API

## Setup
1. Make sure MySQL is running and create the database:
   ```sql
   CREATE DATABASE employee_department_api_db;
   ```
2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
3. Install dependencies and configure the database:
   ```powershell
   python -m pip install -r requirements.txt
   Copy-Item .env.example .env
   ```
   Set your MySQL credentials in `.env`. Do not commit this local file.
4. Start the API:
   ```powershell
   python -m uvicorn main:app --reload
   ```
5. Open Swagger UI at <http://127.0.0.1:8000/docs>.

The API creates its tables when it starts. It provides CRUD endpoints for employees and departments, plus an endpoint to list departments for an employee. Application logs are written under `logs/`.
