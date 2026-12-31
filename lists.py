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



#List Basics

lst1= [1, 2]
lst2 = [3, 4]
lst1.append(lst2)
print(lst1)


my_list = ["orange", "banana", "apple"]
my_list.append("strawberry")
print(my_list)


my_list1=[1, 2, 3, 4, 5]
my_list1.clear()
print(my_list1)


my_list2 =[1, 9, 2, 5, 3]
my_list2.sort()
print(my_list2)



#Merge

list1 = [1, 4, 2]
list2 = [2, 5, 9]

def merge(list1, list2):
    res =[]
    for i in range(len(list1)):
        res.append(list1[i])
    for j in range(len(list2)):
        res.append(list2[j])
    res.sort()
    return res

print(merge(list1,list2))


def reverse(lst):
    res =[]
    for i in range(len(lst)):
        res.append(lst[len(lst)-i-1])
    return res

print(reverse(list1))