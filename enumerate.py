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
