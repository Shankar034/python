age= int(input("Age: "))

if age<5:
    print("Free")
elif age<18:
    print("Child price")
elif age<60:
    print("Adult price")
else:
    print("Senior price")





#Combining conditions

day="saturday"
age=20

print(age>=18 and day=="saturday")
print(age<5 or age>60)
print(not age>=18)

if day in ("saturday", "sundary"):
    print("Weekend")


print(0<age<100)

