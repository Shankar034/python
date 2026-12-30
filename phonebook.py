contacts = {"Hari":"9847635647", "Gopal":"9864753676"}
#add

contacts["Madan"]="9877667678"
#update
contacts["Hari"] ="9876753456"
#delete
del contacts["Madan"]
print(len(contacts))
print(contacts)

for name,phone in contacts.items():
    print(f"{name}: {phone}")

for name in sorted(contacts):
    print(name)

#Word Counter
counts={}
text="Fiyana"
for letter in text:
    counts[letter] = counts.get(letter,0)+1
print(counts)
