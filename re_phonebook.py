contacts = {}
while True:
    print("\n1 Add 2 Search 3 Update 4 Delete 5 List 6 Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        name = input("Name: ").strip().title()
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
            print("Found")
            print(f"{name.title()}")
        else:
            print("Not Found")
    elif choice == "3":
        name = input("Update: ").strip().title()
        if name in contacts:
            phone = input("Phone (10 digits): ").strip()
            name.update(phone)
        else:
            print("Not Found")
    elif choice == "4":
        continue

    elif choice =="5":
        continue

    elif choice == "6":
        print("Goodbye")
        break
    else:
        print("Invalid Option")


