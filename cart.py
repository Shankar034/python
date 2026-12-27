items=["copy","pen","book","pencil","board"]
prices=[100, 25,550,10,790]
while True:
    print("\n 1 Add 2 Remove 3 View 4 Total 5 Exit")
    choice = input("Choose: ").strip()
    if choice == "1":
        name=input("Item name: ").strip().lower()
        price=float(input("Price: Rs. "))
        items.append(name)
        prices.append(price)
        print(f"{name} added")
    elif choice == "2":
        name = input("Item to remove: ").strip().lower()
        if name in items:
            position = items.index(name)
            items.pop(position)
            prices.pop(position)
            print(f"{name} removed")
        else:
            print("Item not found")
    elif choice == "3":
        if not items:
            print("Cart is empty") 
        else:
            for i in range(len(items)):
                print(f"{i+1}. {items[i]:<15} Rs. {prices[i]:>9,.2f}")
    elif choice == "4":
        if not items:
            print("Cart is empty")
        else:
            cheapest = items[prices.index(min(prices))]
            pricist = items[prices.index(max(prices))]
            print(f"Total: Rs. {sum(prices):,.2f}")
            print(f"Cheapest: {cheapest}")
            print(f"Most expensive: {pricist}")
    elif choice == "5":
        print("Goodbye")
        break
    else:
        print("Invalid option")

