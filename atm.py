pin=input("ATM PIN: ")
balance=10000
if pin=='1234':
    choice=int(input("1 Check balance\t 2 Withdraw \t 3 Deposit  "))
    if choice==1:
        print(balance)
    elif choice==2:
        amount=int(input("Enter Amount : "))
        if amount>0 :
            if amount %100==0:
                if amount<=balance and amount<=20000:
                    print("Transaction Sucessful")
                    balance-=amount
                else:
                    print("Enter Valid Amount")
            else:
                print("Enter Multiple of 500 and 1000")
        else:
            print("Enter Positive Amount")
    elif choice==3:
        depo=int(input("Enter Positive Amount"))
        balance+=depo
        print(f"Balance is : {balance:,.2f} Now ")
    else:
        print("Invalid Option")
else:
    print("Wrong PIN")