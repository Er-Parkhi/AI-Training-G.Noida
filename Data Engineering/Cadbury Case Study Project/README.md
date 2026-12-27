# Cadbury Sales and Distribution ETL

This project processes the four source CSV files in `data/`, validates and
transforms the records, writes reports and charts under `output/`, and loads
the results into MySQL.

## Setup

1. Start MySQL and create a user that can create databases and tables.
2. Copy `.env.example` to `.env` and set your MySQL credentials.
3. Create and activate a virtual environment, then install dependencies:

   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

The pipeline creates `cadbury_data_engineering_db` if it does not exist. The
database account must have permission to create it.

## Run the ETL pipeline

```powershell
python main.py
```

The pipeline reloads the valid database tables on each run and stores rejected
records with their source values, source row number, rejection reasons,
timestamp, and batch ID.

## Run the API

```powershell
uvicorn api:app --reload
```

Run the load with explicit database replacement confirmation:

```text
POST http://127.0.0.1:8000/etl/run?confirm_database_replace=true
```

## Outputs

- `output/cleaned/`: cleaned source datasets
- `output/consolidated/`: separate consolidated sales and inventory datasets
- `output/rejected/`: rejected datasets and combined rejection records
- `output/reports/`: ETL summary, exploration report, and business report CSVs
- `output/reports/pandas_analytics/`: 25 assignment results, plus join and pivot outputs
- `output/reports/charts/`: ten PNG charts
- `logs/etl.log`: pipeline execution log

SQL DDL and the 25 sample analytics queries are in `sql/`.
