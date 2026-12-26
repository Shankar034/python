number=54
power_of_two=1
while power_of_two<=number:
    power_of_two*=2

# print(power_of_two)

#Break
for i in range(10):
    if i==6:
        break
    # print(i)


#continue
for i in range(1,6):
    if i%2==0:
        continue
    # print(i)


#Nested Loop

rows = 3
cols = 2
for i in range(rows):
    print(f"Outer loop iteration: {i}")

    for j in range(cols):
        print(f"Inner loop iteration: {j}")


#print a 2x3 rectangle of stars

for row in range(2):
    line = ""
    for col in range(3):
        line += "*"
    print(line)


rows = 2
cols = 3
for i in range(rows):
    line = ""
    for j in range(1, cols + 1):
        line += str(j) + " "
    print(line)



#Rectangle pattern of stars(*)
rows= int(input("Rows: "))
cols= int(input("Cols: "))



for i in range(rows):
    line = ""
    for j in range(cols):
        line +="*"
    print(line)

#For loops and range


for i in range(5):
    print(i)

for i in range(1,6):
    print(i)

for i in range(10,0,-2):
    print(i)

#loops over each character

for letter in "Nepal":
    print(letter)

total = 0
for n in range(1,101):
    total += n
print(total)


for row in range(1,4):
    for col in range(1, 4):
        print(row*col, end="\t")
    print()
