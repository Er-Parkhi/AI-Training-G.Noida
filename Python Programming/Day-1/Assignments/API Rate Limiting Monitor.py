'''
API Rate Limiting Monitor
Problem Statement
A backend service stores API request timestamps per user in a dictionary.
You need to implement a monitoring program to identify users violating rate-limit rules.
Input Example
api_usage = {

    "user1": [10, 20, 30, 50, 55, 58],

    "user2": [15, 70],

    "user3": [5, 10, 15, 20, 25, 30, 35]

}
Assume timestamps are in seconds.
Requirements
A user can make at most 5 requests within any 60-second window.
Detect all users who violate this rule.
For each user, store:
total requests
whether blocked
first violation window
Generate monitoring summary.
Logic Used
dictionary with list values
sliding window logic
validation rules
report generation
'''

 

# API Rate Limiting Monitor
api_usage = {
    "user1": [10, 20, 30, 50, 55, 58],
    "user2": [15, 70],
    "user3": [5, 10, 15, 20, 25, 30, 35]
}
 
# Dictionary to store user reports
monitoring_report = {}

# Process each user
for user, timestamps in api_usage.items():
    total_requests = len(timestamps)
    blocked = False
    first_violation = None
 
    # Sliding window logic
    for i in range(len(timestamps)):
        count = 0
        for j in range(i, len(timestamps)):
            if timestamps[j] - timestamps[i] < 60:
                count = count + 1
            else:
                break
 
        # Check rate limit
        if count > 5:
            blocked = True
            first_violation = (
                timestamps[i],
                timestamps[i] + 60
            )
            break
 
    # Store user details
    monitoring_report[user] = {
        "total_requests": total_requests,
        "blocked": blocked,
        "first_violation_window": first_violation
    }
 
# Display monitoring report
print("\nAPI MONITORING SUMMARY")
for user, details in monitoring_report.items():
    print("\nUser:", user)
    print("Total Requests:", details["total_requests"])
    print("Blocked:", details["blocked"])
    print("First Violation Window:", details["first_violation_window"])
print("\nFINAL SUMMARY")
 
total_users = len(monitoring_report)
blocked_users = 0
for user in monitoring_report:
    if monitoring_report[user]["blocked"]:
        blocked_users = blocked_users + 1
print("Total Users:", total_users)
print("Blocked Users:", blocked_users)
print("Allowed Users:", total_users - blocked_users)
 