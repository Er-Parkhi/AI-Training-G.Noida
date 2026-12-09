for i in range(1,10):
    if i==3:
        print(i)
        break;
        
#employee ID 1 to 50
#Process employee IDs using a loop
#skip aall divisible by 5(maintenance records)
#stop processing immediately if employee ID 37 is encounterend (critical termination case)
#print only employee IDs that are greater than 20



# Employee ID 1 to 50
# Process employee IDs using a loop
for i in range(1, 51):
    # Stop processing if employee ID is 37
    if i == 37:
        print("Critical termination: Employee ID 37 encountered")
        break

    # Skip IDs divisible by 5
    if i % 5 == 0:
        continue
 
    # Print only employee IDs greater than 20
    if i > 20:
        print(i)

 