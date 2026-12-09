# Employee Salary Bonus Calculation
rating = int(input("Enter employee rating: "))
experience = float(input("Enter years of experience: "))
status = input("Enter project delivery status: ")
salary = float(input("Enter employee salary: "))

# Calculate bonus percentage
if rating == 5 and experience > 10 and status == "on time":
    bonus = 30
elif rating == 4 and experience > 7 and status == "on time":
    bonus = 20
elif rating == 3 and experience > 10 and status == "on delay":
    bonus = 5
else:
    bonus = 0
 
# Calculate bonus amount
bonus_amount = salary * bonus / 100
 
# Calculate total salary
total_salary = salary + bonus_amount
 
# Display results
print("\nEmployee Salary Details")
print("Bonus Percentage:", bonus, "%")
print("Bonus Amount:", bonus_amount)
print("Total Salary:", total_salary)

 