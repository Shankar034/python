year=int(input("Enter Year : "))
if year%4==0 and year%100!=0:
    result="LEAP"
elif year%100==0:
    if year%400==0:
        result="LEAP"
    else:
        result="NOT LEAP"
else:
    result="NOT LEAP"


print(f"Year : {year} is {result}")
