contacts = {"Ram":"9832335234", "Sita":"9823412345"}

contacts["Hari"] ="9845273673"
contacts["Ram"] ="9876165348"

print(contacts["Sita"])

print(contacts.get("Zara", "Not found"))


print("Ram" in contacts)

del contacts["Hari"]
print(len(contacts))

for name, phone in contacts.items():
    print(f"{name} : {phone}")

for name in sorted(contacts):
    print(name)

#Counting with a dictionary

counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) +1
print(counts)