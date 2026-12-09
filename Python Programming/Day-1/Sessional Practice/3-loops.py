# Print numbers from 1 to 9
for i in range(1, 10):
    print(f"The value would be {i}")
 
# List of even numbers
even_numbers = []
for i in range(1, 50):
    if i % 2 == 0:
        even_numbers.append(i)
print("\nEven numbers:", even_numbers)
 
# Sum of even numbers
total_sum = sum(even_numbers)
print("Total sum of even numbers is:", total_sum)
 
# Count of even numbers
count_even = len(even_numbers)
print("Count of even numbers is:", count_even)
 
# List of odd numbers
odd_numbers = []
for i in range(1, 50):
    if i % 2 != 0:
        odd_numbers.append(i)
print("\nOdd numbers:", odd_numbers)
 
# Sum of odd numbers
sum_odd = sum(odd_numbers)
print("Total sum of odd numbers is:", sum_odd)
 
# Count of odd numbers
count_odd = len(odd_numbers)
print("Count of odd numbers is:", count_odd)
 
# Average of odd numbers
average_odd = sum_odd / count_odd
print("Average of odd numbers is:", average_odd)
 
# Count all numbers
count_all = count_even + count_odd
print("Count of all numbers is:", count_all)
 