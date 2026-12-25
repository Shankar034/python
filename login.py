#login

username="admin"
password="python123"


i=1
while i<=3:
    user=input("Enter Username: ")
    pw= input("Enter Password: ")
    if user == "admin" and pw =="python123":
        print("Welcome")
        break
    else:
        print(f"Attempts left: {3-i}")
        
    i+=1
    continue

if i==4:
    print("Account locked")



#Multiplication table


num=int(input("You want table of: "))
j=1
while j<=10:
    print(f"{num} x {j} = {num*j} \n")
    j+=1
