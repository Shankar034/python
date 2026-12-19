name= input("Full name: ")
email= input("Email: ")

#Clean the name: split() drops extra spaces, join() rebuilds with 

name= " ".join(name.split()).title()


#Clean the email

email= email.strip().lower()

print("Name:", name)
print("Email:",email)


if "@" in email and "." in email:
    print("Valid")
    username= email.split("@")[0]
    print("Username:", username)
else:
    print("Invalid")


#Initials

initials=""
for part in name.split():
    initials+=part[0]+"."


print("Initials:", initials)


#Palindrome


word= input("Enter a word: ").strip().lower()
if word==word[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")