students = 5
days = 5
for i in range(1,students + 1):
    count = 0
    print(f"For Student {i}")
    for j in range(1, days +1):
        att=input(f"Enter p/a of student {i} : ").strip().lower()
        if att not in ("p", "a"):
            print("Enter correct choice !")
        else:
            if att == "p":
                count +=1
    print(f"Attendance : {count}/5")
    if count < days*75/100:
        print("LOW ATTENDANCE")
        
        
            
