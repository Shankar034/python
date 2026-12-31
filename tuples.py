point = (27.7, 85.2)
print(point[0])
lat,lon = point

single = (5,)


def min_max(numbers):
    return min(numbers), max(numbers)
low, high = min_max([4, 9, 2])


#Sets: unordered collections with NO duplicates

guests = {"Ram", "Sita", "Hari"}
guests.add("Gita")
guests.add("Ram")
guests.discard("Zara")

print("Ram" in guests)
print(len(guests))
print(guests)



unique = set([1, 2, 2, 3, 3, 3])

a = {"Ram", "Sita", "Hari"}
b = {"Sita", "Gita"}

#union: everyone
print(a | b)

#intersection: in both
print(a & b)

#difference: in a but not b

print( a -b)

#in exactly one of them

print(a ^ b)


#Read-Only ordered collection of elements. Unlike lists, once created, tuples cannot be modified.

fruits = ("apple", "banana", "cherry")
colors = "red", "green", "blue"

first_fruit = fruits[0]

#tuple with a single element needs a trailing comma

single_item = ("apple",) #This is a tuple
not_a_tuple = ("apple")  #This is a string

