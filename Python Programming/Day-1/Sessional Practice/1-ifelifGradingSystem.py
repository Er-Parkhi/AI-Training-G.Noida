marks=int(input("Enter your marks"))
if (marks>=0 and marks<=40):
     print(f"Grade F")
elif (marks>=41 and marks<=60):
    print(f"Grade B")
elif (marks>=61 and marks<=80):
    print(f"Grade A")
elif (marks>=81 and marks<=100):
     print(f"Outstanding")
else:
     print(f"Invaid marks")