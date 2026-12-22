# Housing Maintenance ETL Project (Beginner Version)

## 1. What this project does
This project reads the raw housing maintenance CSV, cleans the data, separates invalid rows,
creates useful business columns, saves CSV reports, optionally loads valid rows into MySQL,
and prints 15 basic business analytics.

## 2. Project structure
```text
housing_maintenance_etl/
├── config/
│   ├── __init__.py
│   └── logger.py
├── data/
│   └── housing_maintenance_raw.csv
├── services/
│   ├── extract_service.py
│   ├── transform_service.py
│   ├── load_service.py
│   └── analytics_service.py
├── api.py
├── output/
├── logs/
├── .env.example
├── requirements.txt
└── main.py
```

## 3. Setup
Open a terminal in this folder and run:

```bash
python -m venv venv
```

Activate it:
- Windows: `venv\\Scripts\\activate`
- Mac/Linux: `source venv/bin/activate`

Install packages:

```bash
pip install -r requirements.txt
```

Put the supplied `housing_maintenance_raw.csv` file inside the `data` folder.

## 4. Run without MySQL
The ETL and CSV reports work without MySQL:

```bash
python main.py
```

The project creates:
- `output/cleaned_maintenance.csv`
- `output/rejected_records.csv`
- `output/etl_summary.csv`
- `logs/etl.log`

## 5. Run from Swagger UI
Install the requirements, then open a terminal in this project folder and start the API:

```bash
uvicorn api:app --reload
```

Open `http://127.0.0.1:8000/docs`, expand `POST /etl/run`, and select **Try it out** then
**Execute**. The response includes the ETL summary. `GET /health` checks that the API is
running. The ETL reports are written to the same `output` and `logs` folders as the CLI run.

## 6. Optional MySQL setup
Create the database in MySQL:

```sql
CREATE DATABASE housing_maintenance_db;
```

Copy `.env.example` to `.env` and enter your own MySQL username and password.
Then run `python main.py` again.

The table is created automatically the first time, and `request_id` is set as its primary
key. Before inserting, the program checks which IDs are already present, so rerunning the
pipeline will not insert the same request IDs again.

## 7. Important notes
- Invalid email addresses, mobile numbers and ratings are changed to null and logged.
- Invalid mandatory data, category/status, dates and financial values are written to
  `rejected_records.csv` with a `rejection_reason`.
- Missing paid amounts become zero.
- Missing completion dates are not filled with today's date.
- SLA limits: High 24 hours, Medium 48 hours, Low 72 hours.
- Satisfaction: 4-5 Satisfied, 3 Neutral, 1-2 Dissatisfied.

## 8. How to explain this project
1. Extract: read the CSV using Pandas.
2. Transform: clean values, validate rows and create new columns.
3. Load: save clean data to CSV and optionally MySQL.
4. Analytics: calculate totals, group records and filter requests.
5. Logging: record progress and errors in `logs/etl.log`.

Read each Python file and practise explaining each function before your demonstration.
