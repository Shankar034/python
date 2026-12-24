grade=int(input("Enter Grade: "))
if grade>=1 and grade<=100:
    if grade>=80:
        result="A "
    elif grade>=60:
        result="B "
    elif grade>=40:
        result="C "
    else:
        result="F "
    print(f"Your grade is :{result}")
else:
    print("Invalid")
