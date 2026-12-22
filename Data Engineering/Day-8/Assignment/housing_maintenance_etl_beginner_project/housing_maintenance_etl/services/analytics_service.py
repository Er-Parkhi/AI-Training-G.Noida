import pandas as pd

def run_analytics(data):
    """Run the 15 requested beginner-level business analytics."""
    print("\n========== BUSINESS ANALYTICS ==========")
    print("1. Total requests:", len(data))
    print("\n2. Requests by tower:\n", data.groupby("tower").size())
    print("\n3. Requests by category:\n", data.groupby("maintenance_category").size())
    print("\n4. High priority requests:\n", data[data["priority"] == "High"])
    print("\n5. Pending and in-progress requests:\n",
          data[data["status"].isin(["Open", "In Progress"])])
    print("\n6. Total maintenance cost:", data["maintenance_cost"].sum())
    print("7. Total amount collected:", data["paid_amount"].sum())
    print("8. Total outstanding amount:", data["outstanding_amount"].sum())

    tower_cost = data.groupby("tower")["maintenance_cost"].sum()
    print("\n9. Tower with highest maintenance cost:\n", tower_cost.idxmax(), tower_cost.max())

    print("\n10. Average resolution hours by category:\n",
          data.groupby("maintenance_category")["resolution_hours"].mean())
    print("\n11. SLA breached requests:\n", data[data["sla_status"] == "SLA Breached"])
    print("\n12. Average rating by category:\n",
          data.groupby("maintenance_category")["resident_rating"].mean())
    print("\n13. Top five expensive requests:\n",
          data.nlargest(5, "maintenance_cost")[["request_id", "maintenance_cost"]])
    print("\n14. Residents with outstanding payments:\n",
          data[data["outstanding_amount"] > 0][
              ["request_id", "resident_name", "outstanding_amount"]])

    completed = (data["status"] == "Completed").sum()
    percentage = completed / len(data) * 100 if len(data) else 0
    print("\n15. Completion percentage:", round(percentage, 2), "%")
