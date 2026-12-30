students = set()
repeated = 0

while True:
    name=input("Enter Name/(DONE to stop) : ").strip().upper()
    if name == "DONE":
        break
    elif name == "":
        print("Empty Name")
        continue
    elif name in students:
        print(f"Student {name} already exists")
        repeated += 1
    else:
        students.add(name)
        print(f" {name} added successfully")

print(f" Total Names are : {len(students)} \n Duplicate Names are : {repeated}")
for roll, s in enumerate(sorted(students), start =1):
    print(f"Roll No {roll}: ",s.title())



    