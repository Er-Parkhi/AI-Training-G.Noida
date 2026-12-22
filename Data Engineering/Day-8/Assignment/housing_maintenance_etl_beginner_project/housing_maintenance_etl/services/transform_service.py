import re
import pandas as pd
import numpy as np
from datetime import datetime
from config.logger import get_logger

logger = get_logger()

def clean_text(value):
    if pd.isna(value):
        return ""
    value = str(value).strip()
    value = re.sub(r"\s+", " ", value)
    if value.lower() in ["", "na", "n/a", "null", "none", "nan", "-"]:
        return ""
    return value

def clean_money(value):
    value = clean_text(value)
    value = value.replace("₹", "").replace("$", "").replace(",", "")
    try:
        return float(value) if value else np.nan
    except ValueError:
        return np.nan

def parse_date(value):
    value = clean_text(value)
    if not value:
        return pd.NaT
    if re.match(r"^\d{4}-\d{2}-\d{2}(?:\s|$)", value):
        return pd.to_datetime(value, errors="coerce")
    return pd.to_datetime(value, errors="coerce", dayfirst=True)

def transform_data(raw_data):
    data = raw_data.copy()
    data.columns = [re.sub(r"[^a-z0-9]+", "_", c.strip().lower()).strip("_")
                    for c in data.columns]

    # Replace blank and common null placeholders in every column.
    for column in data.columns:
        data[column] = data[column].apply(clean_text)

    # Remove exact duplicate rows first.
    exact_duplicates = int(data.duplicated().sum())
    data = data.drop_duplicates().copy()
    after_duplicates = len(data)

    # Keep a reason for each rejected row.
    rejected = []
    valid_rows = []

    for _, row in data.iterrows():
        row = row.copy().astype(object)
        reasons = []

        # ID validation
        request_id = clean_text(row.get("request_id", ""))
        if not request_id:
            reasons.append("Missing request_id")
        elif data["request_id"].duplicated().loc[row.name]:
            reasons.append("Duplicate request_id")
        row["request_id"] = request_id

        # Resident name: remove special characters and use title case.
        name = re.sub(r"[^A-Za-z .'-]", "", clean_text(row.get("resident_name", "")))
        row["resident_name"] = name.title() if name else "Unknown Resident"

        # Tower and flat validation
        tower = clean_text(row.get("tower", "")).upper()
        tower = re.sub(r"^TOWER\s*", "", tower)
        if not re.fullmatch(r"[A-Z]", tower):
            reasons.append("Invalid or missing tower")
        row["tower"] = tower

        flat = clean_text(row.get("flat_number", ""))
        if flat.endswith(".0"):
            flat = flat[:-2]
        if not flat:
            reasons.append("Missing flat number")
        row["flat_number"] = flat

        # Email and mobile errors are set to null, not rejected.
        email = clean_text(row.get("email", "")).lower()
        if email and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            logger.warning("Invalid email for request %s", request_id)
            email = np.nan
        row["email"] = email

        mobile = re.sub(r"\D", "", clean_text(row.get("mobile", "")))
        if mobile.startswith("91") and len(mobile) == 12:
            mobile = mobile[2:]
        if mobile and len(mobile) != 10:
            logger.warning("Invalid mobile for request %s", request_id)
            mobile = np.nan
        row["mobile"] = mobile if mobile else np.nan

        # Category standardization
        category_text = clean_text(row.get("maintenance_category", "")).lower()
        category_map = {
            "plumbing": "Plumbing", "plumb": "Plumbing",
            "electricity": "Electrical", "electrical": "Electrical",
            "security": "Security", "housekeeping": "Housekeeping",
            "elevator": "Elevator", "water-supply": "Water Supply",
            "water supply": "Water Supply", "watersupply": "Water Supply"
        }
        category = category_map.get(category_text)
        if not category:
            reasons.append("Unknown or missing maintenance category")
        row["maintenance_category"] = category

        # Priority standardization
        priority = clean_text(row.get("priority", "")).lower()
        priority_map = {"high": "High", "medium": "Medium", "low": "Low", "urgent": "High"}
        row["priority"] = priority_map.get(priority, "Medium")

        # Status standardization
        status = clean_text(row.get("status", "")).lower()
        status_map = {
            "open": "Open", "pending": "Open",
            "in-progress": "In Progress", "in progress": "In Progress",
            "inprogress": "In Progress", "completed": "Completed",
            "closed": "Completed"
        }
        status = status_map.get(status)
        if not status:
            reasons.append("Unknown or missing status")
        row["status"] = status

        # Amount cleaning and validation
        cost = clean_money(row.get("maintenance_cost", ""))
        paid = clean_money(row.get("paid_amount", ""))
        if pd.isna(cost):
            reasons.append("Missing or invalid maintenance cost")
        elif cost < 0:
            reasons.append("Negative maintenance cost")
        if pd.isna(paid):
            paid = 0.0
        elif paid < 0:
            reasons.append("Negative paid amount")
        if not pd.isna(cost) and paid > cost:
            reasons.append("Paid amount is greater than maintenance cost")
        row["maintenance_cost"] = cost
        row["paid_amount"] = paid

        # Datetime conversion and validation
        request_date = parse_date(row.get("request_datetime", ""))
        completion_date = parse_date(row.get("completion_datetime", ""))
        if pd.isna(request_date):
            reasons.append("Invalid or missing request datetime")
        if not pd.isna(request_date) and not pd.isna(completion_date):
            if completion_date < request_date:
                reasons.append("Completion datetime is before request datetime")
        if status == "Completed" and pd.isna(completion_date):
            reasons.append("Completed request has no completion datetime")
        row["request_datetime"] = request_date
        row["completion_datetime"] = completion_date

        # Rating must be 1 to 5. Invalid ratings become null.
        rating_text = clean_text(row.get("resident_rating", ""))
        try:
            rating = float(rating_text) if rating_text else np.nan
            if not pd.isna(rating) and (rating < 1 or rating > 5 or not rating.is_integer()):
                logger.warning("Invalid rating for request %s", request_id)
                rating = np.nan
        except ValueError:
            logger.warning("Invalid rating for request %s", request_id)
            rating = np.nan
        row["resident_rating"] = rating

        if reasons:
            row["rejection_reason"] = "; ".join(reasons)
            rejected.append(row)
        else:
            valid_rows.append(row)

    cleaned = pd.DataFrame(valid_rows)
    rejected_data = pd.DataFrame(rejected)

    if not cleaned.empty:
        # Feature engineering
        cleaned["outstanding_amount"] = cleaned["maintenance_cost"] - cleaned["paid_amount"]
        cleaned["payment_status"] = np.where(
            cleaned["paid_amount"] == 0, "Unpaid",
            np.where(cleaned["paid_amount"] >= cleaned["maintenance_cost"], "Paid", "Partially Paid")
        )
        cleaned["resolution_hours"] = (
            cleaned["completion_datetime"] - cleaned["request_datetime"]
        ).dt.total_seconds() / 3600
        cleaned["request_year"] = cleaned["request_datetime"].dt.year
        cleaned["request_month"] = cleaned["request_datetime"].dt.month
        cleaned["request_day"] = cleaned["request_datetime"].dt.day

        def sla(row):
            if pd.isna(row["completion_datetime"]):
                return "Pending"
            limit = {"High": 24, "Medium": 48, "Low": 72}[row["priority"]]
            return "Within SLA" if row["resolution_hours"] <= limit else "SLA Breached"

        cleaned["sla_status"] = cleaned.apply(sla, axis=1)
        def satisfaction(rating):
            if pd.isna(rating): return "Not Rated"
            if rating >= 4: return "Satisfied"
            if rating == 3: return "Neutral"
            return "Dissatisfied"
        cleaned["resident_satisfaction"] = cleaned["resident_rating"].apply(satisfaction)
        cleaned["processed_datetime"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    logger.info("Exact duplicates removed: %s", exact_duplicates)
    logger.info("Valid records: %s; rejected records: %s", len(cleaned), len(rejected_data))
    summary = {
        "total_raw_records": len(raw_data),
        "exact_duplicate_records": exact_duplicates,
        "records_after_duplicate_removal": after_duplicates,
        "valid_records": len(cleaned),
        "rejected_records": len(rejected_data)
    }
    return cleaned, rejected_data, summary
