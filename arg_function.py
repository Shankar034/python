def square_number(n):
    return n*n

input_num = int(input("Enter Num : "))
result = square_number(input_num)
print(f"Result of {input_num} x {input_num} is : {result}")



#Sigma Function

def sigma(n):
    sum = 0
    for i in range(1, n+1):
        sum += i
    return sum

num = int(input("Enter number : "))
print(f"Sum of {num} : {sigma(num)}")



def is_valid(username,password):
    if username == "admin" or (username =="user" and password =="test@123"):
        return True
    else:
        return False

user= input("Username: ").strip().lower()
pass1=input("Password: ").strip()

print(is_valid(user, pass1))
