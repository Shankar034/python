b1=4
b2=5
b3=(b1*b2)>(b1+b2)
print("b3 is : ",{b3})

print("\n\n\n")

print(f"b3={b3}")





print("\n\n\n")

c1=True
c2=True
c3=False


c4=c1 and c2 and (not c3)

print(f"c4 = {c4}")








print("\n\n\n\n")


age=19
has_license=True
has_insurance=True

result=age>=18 and has_license and has_insurance

print(f" He is eligible to Drive the vehicle : {result}")




print("\n\n")

has_license=True
has_space=True
has_experience=False

can_sell_regular_pet=(has_license or has_experience) and has_space
can_sell_exotic_pet=has_license and has_experience and has_space
cannot_sell_any_pet=(not has_license and not has_experience) or not has_space


can_sell_regular_pet=True
can_sell_exotic_pet=False
cannot_sell_any_pet=False

print("can sell regular pet:", can_sell_regular_pet)
print("can sell exotic pet:", can_sell_exotic_pet)
print("cannot sell any pet:", cannot_sell_any_pet)
