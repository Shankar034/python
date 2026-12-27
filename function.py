def greet():
    print("Welcome to Coddy")


greet()
print("New session...")
greet()
print("Another session...")
greet()

#print large number


def print_large_number():
    print(500500)


n = int(input("Enter Num: "))

for i in range(n):
    print_large_number()


#print is even

def is_even(number):
    if number % 2 == 0:
        print(f"{number} is even")
    else:
        print(f"{number} is odd")

for i in range(12,28):
    is_even(i)

for i in range(18, 88):
    is_even(i)