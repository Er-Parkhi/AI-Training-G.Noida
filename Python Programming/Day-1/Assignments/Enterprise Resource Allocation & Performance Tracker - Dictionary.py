'''
Problem Statement:
Enterprise Resource Allocation & Performance Tracker
Scenario:
You are working as a Technology Architect in a corporate organization. You need to design a Resource Allocation & Performance Tracking System using Python dictionaries.
The system should manage:
Employees  
Projects  
Task assignments
Performance ratings
Requirements: Data Structure Design
Create a nested dictionary structure like:
organization = {
    "employees": {
        "E101": {
            "name": "Amit",
            "skills": ["Python", "SQL"],
            "projects": {
                "P1": {"hours": 120, "rating": 4.5},
                "P2": {"hours": 60, "rating": 4.0}
            }
        },
        ...
    },
    "projects": {
        "P1": {"name": "AI Platform", "budget": 500000},
        "P2": {"name": "Data Migration", "budget": 200000}
    }
}
Functional Requirements
A. Add / Update Employee
Add a new employee
Update skills dynamically (avoid duplicates)
B. Assign Project to Employee
Assign project with:
Hours worked
Performance rating
If project already exists → update values
C. Calculate Employee Performance Score
Formula:  
Performance Score = (Sum of (hours * rating)) / Total hours
D. Find Top Performer
Return employee with highest performance score
E. Skill-Based Search
Find employees who:
Have ALL required skills (e.g., Python + SQL)
Are working on at least 1 project
F. Project Utilization Report
For each project:
Total hours spent
Number of employees assigned
Average rating
G. Edge Case Handling
Employee without project
Division by zero
Invalid IDs
Duplicate skill entries
Constraints:
Use only dictionaries (no external DB or pandas)
Use nested dictionaries extensively
Must use:
Dictionary comprehension
.get() method
Exception handling
Iteration over nested structures
Expected Output Example:
Top Performer: E101 (Amit) → Score: 4.42

Project Report:
P1 → Total Hours: 200, Avg Rating: 4.3, Employees: 3
Employees with skills [Python, SQL]:
E101, E104
'''



# ENTERPRISE RESOURCE ALLOCATION & PERFORMANCE TRACKER
# 1. Organization Dictionary
organization = {
    "employees": {
        "E101": {
            "name": "Amit",
            "skills": ["Python", "SQL"],
            "projects": {
                "P1": {"hours": 120, "rating": 4.5},
                "P2": {"hours": 60, "rating": 4.0}
            }
        },
        "E102": {
            "name": "Rahul",
            "skills": ["Java", "SQL"],
            "projects": {
                "P1": {"hours": 80, "rating": 4.0}
            }
        },
        "E103": {
            "name": "Priya",
            "skills": ["Python", "Azure"],
            "projects": {
                "P2": {"hours": 100, "rating": 4.8}
            }
        },
        "E104": {
            "name": "Neha",
            "skills": ["Python", "SQL", "Azure"],
            "projects": {
                "P1": {"hours": 100, "rating": 4.5}
            }
        },
        "E105": {
            "name": "Vikas",
            "skills": ["Git", "Docker"],
            "projects": {}
        }
    },
    "projects": {
        "P1": {"name": "AI Platform", "budget": 500000},
        "P2": {"name": "Data Migration", "budget": 200000}
    }
}
 
# 2. Add Employee
def add_employee(emp_id, name, skills):
    if emp_id in organization["employees"]:
        print("Employee already exists!")
    else:
        skills = list(dict.fromkeys(skills))
        organization["employees"][emp_id] = {
            "name": name,
            "skills": skills,
            "projects": {}
        }
        print("Employee added successfully!")
 
# 3. Update Employee Skills
def update_skills(emp_id, new_skills):
    if emp_id in organization["employees"]:
        skills = organization["employees"][emp_id]["skills"]
        for skill in new_skills:
            if skill not in skills:
                skills.append(skill)
        print("Skills updated successfully!")
    else:
        print("Invalid Employee ID!")
 
# 4. Assign Project to Employee
def assign_project(emp_id, project_id, hours, rating):
    try:
        if emp_id not in organization["employees"]:
            print("Invalid Employee ID!")
            return
        if project_id not in organization["projects"]:
            print("Invalid Project ID!")
            return
        hours = float(hours)
        rating = float(rating)
        if hours < 0 or rating < 0 or rating > 5:
            print("Invalid hours or rating!")
            return
        organization["employees"][emp_id]["projects"][project_id] = {
            "hours": hours,
            "rating": rating
        }
        print("Project assigned successfully!")
    except ValueError:
        print("Enter valid numeric values!")
 
# 5. Calculate Employee Performance
def calculate_performance(emp_id):
    employee = organization["employees"].get(emp_id)
    if employee is None:
        print("Invalid Employee ID!")
        return None
    total_hours = 0
    total_score = 0
    for project_id, details in employee.get("projects", {}).items():
        hours = details.get("hours", 0)
        rating = details.get("rating", 0)
        total_hours = total_hours + hours
        total_score = total_score + (hours * rating)
    if total_hours == 0:
        return 0
    performance = total_score / total_hours
    return performance
 
# 6. Find Top Performer
def find_top_performer():
    scores = {
        emp_id: calculate_performance(emp_id)
        for emp_id, details in organization["employees"].items()
        if details["projects"]
    }
    if len(scores) == 0:
        print("No employees have projects!")
        return
    top_employee = max(scores, key=scores.get)
    name = organization["employees"][top_employee]["name"]
    print("\nTop Performer:", top_employee)
    print("Employee Name:", name)
    print("Performance Score:", round(scores[top_employee], 2))
 
# 7. Search Employees Based on Skills
def search_employees(required_skills):
    print("\nEmployees with skills:", required_skills)
    found = False
    for emp_id, details in organization["employees"].items():
        skills = details.get("skills", [])
        projects = details.get("projects", {})
        if all(skill in skills for skill in required_skills):
            if len(projects) >= 1:
                print(emp_id, "-", details["name"])
                found = True
    if found == False:
        print("No matching employees found!")
 
# 8. Project Utilization Report
def project_report():
    print("\nPROJECT UTILIZATION REPORT")
    for project_id, project_details in organization["projects"].items():
        total_hours = 0
        total_rating = 0
        employee_count = 0
        for emp_id, employee in organization["employees"].items():
            projects = employee.get("projects", {})
            if project_id in projects:
                details = projects[project_id]
                total_hours = total_hours + details.get("hours", 0)
                total_rating = total_rating + details.get("rating", 0)
                employee_count = employee_count + 1
        if employee_count > 0:
            average_rating = total_rating / employee_count
        else:
            average_rating = 0
        print("\nProject ID:", project_id)
        print("Project Name:", project_details.get("name"))
        print("Total Hours:", total_hours)
        print("Employees Assigned:", employee_count)
        print("Average Rating:", round(average_rating, 2))
 
# 9. Main Program
while True:
    print("\n======================================")
    print(" ENTERPRISE RESOURCE MANAGEMENT")
    print("======================================")
    print("1. Add Employee")
    print("2. Update Employee Skills")
    print("3. Assign Project")
    print("4. Calculate Performance")
    print("5. Find Top Performer")
    print("6. Search Employees by Skills")
    print("7. Project Utilization Report")
    print("8. Exit")
    try:
        choice = int(input("\nEnter your choice: "))
        if choice == 1:
            emp_id = input("Enter Employee ID: ")
            name = input("Enter Employee Name: ")
            skills = input("Enter Skills separated by comma: ").split(",")
            skills = [skill.strip() for skill in skills]
            add_employee(emp_id, name, skills)
        elif choice == 2:
            emp_id = input("Enter Employee ID: ")
            skills = input("Enter New Skills separated by comma: ").split(",")
            skills = [skill.strip() for skill in skills]
            update_skills(emp_id, skills)
        elif choice == 3:
            emp_id = input("Enter Employee ID: ")
            project_id = input("Enter Project ID: ")
            hours = input("Enter Hours Worked: ")
            rating = input("Enter Performance Rating: ")
            assign_project(emp_id, project_id, hours, rating)
        elif choice == 4:
            emp_id = input("Enter Employee ID: ")
            score = calculate_performance(emp_id)
            if score is not None:
                print("Performance Score:", round(score, 2))
        elif choice == 5:
            find_top_performer()
        elif choice == 6:
            skills = input("Enter Required Skills separated by comma: ").split(",")
            skills = [skill.strip() for skill in skills]
            search_employees(skills)
        elif choice == 7:
            project_report()
        elif choice == 8:
            print("Exiting Resource Management System!")
            break
        else:
            print("Invalid choice! Enter 1 to 8.")
    except ValueError:
        print("Invalid input! Please enter correct values.")
 