contacts = {}
while True:
    print("\n1 Add 2 Search 3 Update 4 Delete 5 List 6 Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        name = input("Name: ").strip().title()
        if name == "":
            print("Name cannot be EMPTY")
        else:
            if name in contacts:
                print("Already exists")
            else:
                phone = input("Phone (10 digits): ").strip()
                if phone.isdigit() and len(phone) ==10:
                    contacts[name] = phone
                    print("Saved")
                else:
                    print("Invalid phone number")
    elif choice == "2":
        name = input("Search: ").strip().title()
        if name in contacts:
            print(f"{name}: {contacts[name]}")
        else:
            print("Not Found")
    elif choice == "3":
        name = input("Update: ").strip().title()
        if name in contacts:
            phone = input("Phone (10 digits): ").strip()
            if phone.isdigit() and len(phone) ==10:
                contacts[name] =phone
                print("Updated")
            else:
                print("Invalid phone number")
        else:
            print("Not Found")
    elif choice == "4":
        name = input("Delete: ").strip().title()
        if name in contacts:
            del contacts[name]
            print(f"{name} Deleted")
        else:
            print(f"{name} Not Found")

    elif choice =="5":
        if not contacts:
            print("No contacts")
        else:
            print("Contacts in list are: ")
            for name in sorted(contacts):
                print(f"{name} : {contacts[name]}")

    elif choice == "6":
        print("Goodbye")
        break
    else:
        print("Invalid Option")


