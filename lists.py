cart = ["rice", "oil", "salt"]

print(cart[0])
print(cart[-1])
print(cart[0:2])
print(len(cart))


cart.append("sugar")
cart.insert(1, "tea")
cart.remove("oil")
last= cart.pop()
cart[0] = "basmati rice"

print("salt" in cart)


prices = [120, 450, 60]
print(sum(prices), min(prices), max(prices))
prices.sort()

print(sorted(prices, reverse = True))

for price in prices:
    print(price)

for i, item in enumerate(cart, start=1):
    print(i, item)
print(cart)


my_list = [1, 2, "three", True]

length = len(my_list)