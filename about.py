Student={}

while True:
    print("\n----Student Application-----")
    print("1. Add Student")
    print("2. View Student")
    print("3. Check Result")
    print("4. Exit")
    choice=input("Enter your choice")
    if choice=="1":
        name=input("ENter the student name:")
        marks=int(input("Enter the student marks:"))
        Student[name]=marks
        print(f"Student {name} add succesfully!")
    elif choice=="2":
        if not Student:
            print("Student is not Found")
        else:
            for name,marks in Student.items():
                print(f"Student name:{name},Marks:{marks}")
    elif choice=="3":
        name=input("Enter the name of student:")
        if name in Student:
            marks=Student[name]
            if marks>=90:
                print(f"{name} got A grade")
            elif marks>=80:
                print(f"{name} got B grade")
            elif marks>=70:
                print(f"{name} got C grade")
            elif marks>=60:
                print(f"{name}got D grade")
            else:
                print(f"{name} got F grade")
        else:
            print("Student is not Found")
    elif choice=="4":
        print("Exiting the application...")
        break
    else:
        print("Invalid choice please try again")
        
