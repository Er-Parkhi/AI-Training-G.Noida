# Banking and Transaction Management System

## Setup
1. Create the MySQL database: `CREATE DATABASE banking_db;`
2. Create a virtual environment and install: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and set your MySQL credentials.
4. Start the API: `uvicorn main:app --reload`
5. Open Swagger UI at `http://127.0.0.1:8000/docs`.

Tables are created automatically on startup. The API implements the 10 or 14 required CRUD, relationship, search, filter, summary and top-record endpoints. Summary totals are gross sums, not balances.

## Route notes
- Parent resource: `/accounts` (POST, GET), `/accounts/{parent_id}` (GET, PUT, DELETE), `/accounts/{parent_id}/summary` (GET)
- Child resource: `/transactions` (POST, GET), `/transactions/{child_id}` (GET, PUT, DELETE)
- Advanced: `/transactions/search`, `/transactions/filter`, `/transactions/top`
- Static child routes are registered before `/transactions/{child_id}`.

The request schemas enforce minimum name lengths and status values. Business rules enforce positive monetary values, valid parent assignment and active-parent requirements. Parent deletion is blocked while child records exist. Database errors are rolled back and logged.

## Sample data
The supplied assessment sample data can be entered through the POST endpoints in parent-first order. The database IDs start at 1 on an empty database.
