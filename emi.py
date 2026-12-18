yearly_rate=float(input("Enter yearly rate of interest :"))

years=float(input("Enter Number of Years :"))

p=float(input("Enter the principle Amount in Rs :"))


r=yearly_rate/12/100
n=years*12
EMI=p*r*(1+r)**n/((1+r)**n-1)
print("\n\n Monthly EMI is Rs. ")

print(f"{EMI:,.2f}")

print("\n\nTotal Payment is Rs. :")
print(f"{EMI*n:,.2f}")

