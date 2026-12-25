username = "admin"
password = "python1"
max_attempts = 3

logged_in = False
attempt = 1

while attempt <= max_attempts:
    user = input("Username: ")
    pw = input("Password: ")
    if user == username and pw == password:
        logged_in= True
        break
    print(f"Wrong details. Attempts left: {max_attempts-attempt}")
    attempt+=1

if logged_in:
    print("Welcome")
else:
    print("Account locked")