friend=int(input("Number of Friends are : "))
item1= input("What you want to order : ")
cost1=float(input("It costs Rs. : "))
item2= input("You want anything else Sir : ")
cost2=float(input("It costs Rs. : "))
service=10
tax=13


print("\n\n")
print("WELCOME TO FRANSHI RESTURANT")
print("Hello Sir/Ma'am ",item1)
print("Sir ",item2)
print("\n\n")

print("How Much does it costs ?")
print(cost1+cost2)


total=cost1+cost2
service_charge=total*service/100
tax_amount=total*tax/100

print("-"*45)
print("\n")
print(f"Food total:            Rs. {cost1+cost2:.2f}")
print(f"Service charge:        Rs. {service_charge:.2f}")
print(f"Tax:                   Rs. {tax_amount:.2f}")
print(f"Final bill:            Rs. {total+service_charge+tax_amount:.2f}")
print(f"Each of {friend} pays:        Rs. {(total+service_charge+tax_amount)/friend:.2f}")
print("\n")
print("-"*45)


