# Customer and Order Management System

## Run the project
1. Make sure your MySQL server is running.
2. In MySQL Workbench, create the database:
   ```sql
   CREATE DATABASE customer_db;
   ```
3. Copy `.env.example` to `.env` and set your MySQL connection details. Keep `.env` local; it should not be committed.
4. Open a terminal in this project folder and install the packages:
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
5. Start the API:
   ```powershell
   uvicorn main:app --reload
   ```
6. Open Swagger UI at <http://127.0.0.1:8000/docs>.

The `customers` and `orders` tables are created automatically when the API starts. In Swagger, use **POST /customers** first, then use its returned `customer_id` in **POST /orders**. For example:

```json
{
  "customer_name": "Alex Smith",
  "description": "First customer",
  "status": "Active"
}
```

```json
{
  "order_reference": "ORDER-001",
  "order_amount": 49.99,
  "payment_method": "Card",
  "customer_id": 1,
  "status": "Active"
}
```

To see saved rows in MySQL Workbench, refresh the Schemas panel and run:
```sql
USE customer_db;
SELECT * FROM customers;
SELECT * FROM orders;
```

Application messages are written to `logs/application.log`.

## Route notes
- Customer routes: `/customers` (POST, GET) and `/customers/{parent_id}` (GET, PUT, DELETE).
- Order routes: `/orders` (POST, GET) and `/orders/{child_id}` (GET, PUT, DELETE).

The request schemas enforce minimum name lengths and status values. Business rules enforce positive monetary values, valid parent assignment and active-parent requirements. Parent deletion is blocked while child records exist. Database errors are rolled back and logged.

## Sample data
The supplied assessment sample data can be entered through the POST endpoints in parent-first order. The database IDs start at 1 on an empty database.
