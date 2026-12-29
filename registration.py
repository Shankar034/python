participants = set()
duplicates = 0

while True:
    name = input("Participant name (or 'done')").strip().lower()
    if name == "done":
        break
    if name =="":
        print("Name cannot be empty")
        continue
    if name in participants:
        print(f"{name} already registered")
        duplicates +=1
    else:
        participants.add(name)
        print(f"{name} registered")

print("\nParticipants:")
for p in sorted(participants):
    print("-",p.title())
print(f"Total: {len(participants)}, duplicate attempts: {duplicates}")






#Two classes
print("\n\n")
class_a = {"Ram", "Sita", "Hari", "Gita" }
class_b = {"Sita", "Gita", "Mina", "Binod"}

#students in both
print("In both: ", sorted(class_a & class_b))
#Only in A
print("Only in A", sorted(class_a - class_b))

#Only in B 

print("Only in B ",sorted(class_b - class_a))

#At least One

print("At least One",sorted(class_a | class_b))


#Coordinates
print("\n\n")

cities =[
    ("Kathmandu", 27.7, 85.3),
    ("Pokhara", 28.32, 87.33),
    ("Biratnagar",32.33, 86.92),
]
for city, lat, lon in cities:
    print(f"{city:<12} lat {lat:6.2f} lon {lon:>6.2f}")
