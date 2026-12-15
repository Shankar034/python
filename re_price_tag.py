item="RayZr Scotter"
company="Yamaha"
price=319900
downpayment=50
month=12
available=True

remaining=price-price*downpayment/100

month_emi=round(remaining/12,3)
print("\n\n")
print("I have bought", item,"of company",company, "\nWhich has price of Rs.", price)
print("\n")
print("Payed Amount During downpayment is: Rs.",price*50/100)
print("\n")
print("I have to pay in ",month,"Months. \nEach Month has EMI of Rs.",month_emi)
print("\n")
print("The scotter is with me :",available)
print("\n\n")
