#Attendance report 

students = 5 
days = 5

for s in range(1,students+1):
        count=0
        print(f"\nAttendance of Student {s}")
        for d in range(1,days+1):
            while True:
                entry =input(f"Day {d} (p/a): ").strip().lower()
                if entry in ("p", "a"):
                    break
                print("Wrong entry, type p or a")


            if entry == "p":
                count+=1
        percent=count/days*100
        print(f"Present: {count}/{days} =  {percent:.1f}% ")
        if percent < 75:
            print("LOW ATTENDANCE")
        


#Patterns

rows=5
for i in range(1,rows+1):
     print("*"*i)


for i in range(1, rows+1):
    for j in range(1, i+1):
          print(j,end=" ")
    print()


#sum and average
count_marks=5
total=0
highest=None
lowest=None
for i in range(count_marks):
    mark=int(input(f"Mark {i+1}: "))
    total+=mark
    if highest is None or mark > highest:
        highest=mark
    if lowest is None or mark < lowest:
        lowest=mark

print(f"Total: {total}")
print(f"Average: {total/count_marks:.2f}")
print(f"Highest: {highest}")
print(f"Lowest: {lowest}")

     