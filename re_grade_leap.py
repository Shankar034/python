marks= int(input("Marks: "))
if 0<=marks <=100:
    if marks>=80:
        grade="A"
    elif marks>=60:
        grade="B"
    elif marks>=40:
        grade="C"
    else:
        grade="F"
    print(f"Your grade is: {grade}")

else:
    print("Invalid")

year=int(input("Year: "))

is_leap=year % 4 == 0 and (year%100!=0 or year%400==0)
print(f"{year} is {'a leap year' if is_leap else 'not a leap year'}")


