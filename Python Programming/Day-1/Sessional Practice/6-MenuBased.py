employee_skills = ["Python", "SQL", "Azure", "Git", "Docker"]
while True:
    print("\n=========================================")
    print("       Employee Skill Management")
    print("=========================================")
    print("1. Display Skills")
    print("2. Add Skills")
    print("3. Insert Skills")
    print("4. Update Skills")
    print("5. Remove Skills")
    print("6. Search Skills")
    print("7. Count Skills")
    print("8. Sort Skills")
    print("9. Reverse Skills")
    print("10. Copy Skills")
    print("11. Clear Skills")
    print("12. Exit")
    choice = int(input("Enter your choice: "))
 
    # 1. Display Skills
    if choice == 1:
        print("Employee Skills:", employee_skills)
 
    # 2. Add Skills
    elif choice == 2:
        skill = input("Enter skill to add: ")
        employee_skills.append(skill)
        print("Skill added successfully!")
 
    # 3. Insert Skills
    elif choice == 3:
        skill = input("Enter skill to insert: ")
        position = int(input("Enter position (index): "))
        employee_skills.insert(position, skill)
        print("Skill inserted successfully!")
 
    # 4. Update Skills
    elif choice == 4:
        print("Current Skills:", employee_skills)
        position = int(input("Enter index to update: "))
        if 0 <= position < len(employee_skills):
            skill = input("Enter new skill: ")
            employee_skills[position] = skill
            print("Skill updated successfully!")
        else:
            print("Invalid index!")
 
    # 5. Remove Skills
    elif choice == 5:
        skill = input("Enter skill to remove: ")
        if skill in employee_skills:
            employee_skills.remove(skill)
            print("Skill removed successfully!")
        else:
            print("Skill not found!")
 
    # 6. Search Skills
    elif choice == 6:
        skill = input("Enter skill to search: ")
        if skill in employee_skills:
            print("Skill found!")
        else:
            print("Skill not found!")
 
    # 7. Count Skills
    elif choice == 7:
        print("Total number of skills:", len(employee_skills))
 
    # 8. Sort Skills
    elif choice == 8:
        employee_skills.sort()
        print("Skills sorted:", employee_skills)
 
    # 9. Reverse Skills
    elif choice == 9:
        employee_skills.reverse()
        print("Skills reversed:", employee_skills)
 
    # 10. Copy Skills
    elif choice == 10:
        copied_skills = employee_skills.copy()
        print("Copied Skills:", copied_skills)
 
    # 11. Clear Skills
    elif choice == 11:
        employee_skills.clear()
        print("All skills cleared!")
 
    # 12. Exit
    elif choice == 12:
        print("Exiting Employee Skill Management System.")
        break
    else:
        print("Invalid choice!")

 