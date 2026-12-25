correct_pin="1234"
balance=10000
kind=None
amount = 0


pin= input("ATM PIN: ").strip()

if pin != correct_pin:
    print("Wrong PIN")
else:
    print("1. Check balance\n2. Withdraw\n3. Deposit")
    choice= input("Choose an option: ").strip()

    if choice =="1":
        kind="Balance check"
    elif choice=="2":
        amount=int(input("Withdraw amount: Rs. "))
        if amount<=0:
            print("Amount must be positive")
        elif amount % 100 != 0:
            print("Amount must be a multiple of 100")
        elif amount > balance:
            print("Limit is Rs. 20,000 per transaction")
        else:
            balance-=amount
            kind= "Withdrawal"
    elif choice=="3":
        amount = int(input("Deposit amount: Rs. "))
        if amount <= 0:
            print("Amount must be positive")
        else:
            balance += amount
            kind="Deposit"

    else:
        print("Invalid option")


    if kind is not None:
        print("="*45)
        print(f"{'Transaction:':<15}{kind}")
        print(f"{'Amount:':<15}Rs. {amount:,.2f}")
        print(f"{'New balance:':<15}Rs. {balance:,.2f}")
        print("="*45)


