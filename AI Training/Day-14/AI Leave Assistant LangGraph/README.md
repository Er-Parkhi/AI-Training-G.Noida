# AI Leave Assistant

## Run

1. Create and activate a virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your AI endpoint and key.
4. Start the API: `uvicorn main:app --reload`
5. Open `http://127.0.0.1:8000/docs` for Swagger.

Use **POST /analyze-leave** with:

```json
{
  "leave_id": 1,
  "employee_name": "Alex",
  "leave_category": "SICK",
  "leave_days": 2,
  "leave_reason": "Medical appointment and recovery"
}
```

Leave longer than 3 days always requires manager review; leave shorter than 3 days does not.
For exactly 3 days, the assistant decides based on the request details.
