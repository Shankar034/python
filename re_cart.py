items = ["apple", "orange", "guava"]
prices = [300, 150, 400]

while True:
    print("\n\n 1. Add Item\n 2. Remove Item\n 3. View Cart\n 4. Show Total\n 5. Exit\n")
    choice =input("Enter Choice: ").strip()
    if choice == "1":
        item=input("Item Name: ").strip().lower()
        price=float(input("Price: "))
        items.append(item)
        prices.append(price)
        print("Item Added Successfully!")
    elif choice == "2":
        item =input("Item to be removed: ").strip().lower()
        if item not in items:
            print("Item Not Found!")
        else:
            pos=items.index(item)
            items.pop(pos)
            prices.pop(pos)
            print(f"{item} removed")
    elif choice == "3":
        if not items:
            print("Cart is empty")
        else:
            for i in range(len(items)):
                print(f"{i+1}.  {items[i]:<15} Rs. {prices[i]:>9,.2f}")
    elif choice =="4":
        if not items:
            print("Cart is empty")
        else:
            cheapest = items[prices.index(min(prices))]
            expensive = items[prices.index(max(prices))]
            print(f"Total: Rs. {sum(prices):,.2f}")
            print(f"Cheapest is :{cheapest}")
            print(f"Expensive is :{expensive}")
    elif choice == "5":
        break
    else:
        print("Invalid option")
