def greet(name, greeting = "Hello"):
    print(name,greeting)

greet("John")

greet("john", "welcome")


def describe_person(name, age=25, city="Unknown"):
    print(f"{name} is {age} years old and lives in {city}")


describe_person("Alice")

describe_person("Bob", 30)

describe_person("Charlie", 35, "New York")


#FizzBuzz

print("Welcome to FizzBuzz")
number = int(input("Enter Number: "))
def FizzBuzz(number):
    if number%3==0 and number%7==0:
        print("FizzBuzz")
    elif number%3 ==0:
        print("Fizz")
    elif number%7 ==0:
        print("Buzz")
    elif "3" in str(number) and (number%7!=0 or number%3!=0):
        print("Almost Fizz")
    else:
        return str(number)

# print(FizzBuzz(number))

for i in range (1, number+1):
    print(FizzBuzz(i))