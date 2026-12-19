principal=float(input("Loan amount: Rs. "))
yearly_rate=float(input("Yearly interest rate %: "))
years=float(input("Loan period in years: "))

r=yearly_rate / 12 /100
n=years*12
emi=principal*r*(1+r)**n / ((1+r)**n - 1)

total_payment=emi*n
total_interest=total_payment-principal

print(f"Monthly EMI:    Rs. {emi:,.2f}")
print(f"Total payment:  Rs. {total_payment:,.2f}")
print(f"Total interest: Rs. {total_interest:,.2f}")


#Seconds Converter
sec=int(input("Seconds: "))
hours=sec//3600
minutes=(sec%3600)//60

secs=sec%60
print(f"{hours}h {minutes}m {secs}s")


#Even or odd

number=int(input("Number: "))
print(number%2==0)
