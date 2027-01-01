#enumerate() function allows to loop through a sequence while
#keeping track of the index position of each item.

names = ["Ram", "Sita", "Hari"]
sales = [52000, 78000, 61000]


#Walks two lists together
for name, amount in zip(names, sales):
    print(name, amount)

pairs = list(zip(sales, names))
#[(52000, 'Ram'), ...]
ranking = sorted(pairs, reverse=True)

for rank, (amount, name) in enumerate(ranking, start=1):
    print(f"{rank}. {name:<8} Rs. {amount:>9,}")


#Nested data: a list of dictionaries

employees =[
    {"name": "Ram", "sales":52000},
    {"name": "Sita", "sales": 78000},
]

print(employees[1]["name"])
employees.append({"name": "Hari", "sales": 61000})
for e in employees:
    print(e["name"], e["sales"])

#Without enumerate()
fruits = ["apple", "banana", "orange"]
for i in range(len(fruits)):
    print(f"Index {i}: {fruits[i]}")

#With enumerate()
fruits = ["apple", "banana", "orange", "pineapple"]
for index,name in enumerate(fruits):
    print(f"Index {index} : {name}")