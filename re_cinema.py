age=int(input("Age: "))
day=input("Day: ").strip().lower()


if age<0:
    print("Invalid age")
else:
    if age <5:
        price=0
    elif age <18:
        price=200
    elif age<60:
        price=400
    else:
        price=250

    if price>0:
        if day=="tuesday":
            price = price/2
        elif day in ("saturday", "sunday"):
            price= price +100

    print(f"Ticket price: Rs. {price:.0f}")