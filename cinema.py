age=int(input("Enter age : "))
day=input("Enter day : ").strip().lower()

if age<5:
    print("Free")
elif age>=5 and age<=17:
    if day == "saturday" or day == "sunday":
        print("Rs. 300")
    elif day =="tuesday":
        print("Rs. 100")
    else:
        print("Rs. 200")
elif age>=18 and age<=59:
    if day == "saturday" or day == "sunday":
        print("Rs. 500")
    elif day =="tuesday":
        print("Rs. 200")
    else:
        print("Rs. 400")
elif age>=60:
    if day == "saturday" or day == "sunday":
        print("Rs. 350")
    elif day =="tuesday":
        print("Rs. 125")
    else:
        print("Rs. 250")
else:
    print("Invalid Age ")



