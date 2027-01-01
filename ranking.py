#Sales Ranking

names =["Gopal", "Ramesh", "Harish", "Narad", "Pappu", "Kanchan"]
sales =[81000, 79000, 72000, 54000, 61000, 46000]

#Put sales first so sorted() ranks by sales, highest first

ranking = sorted(zip(sales, names), reverse=True)

for rank, (sale, name) in enumerate(ranking, start=1):
    print(f"{rank}. {name:<8} Rs. {sale:>8,}")

total = sum(sales)
average = total / len(sales)
print(f"\nTotal: Rs. {total:,}")
print(f"Average: Rs. {average:,.2f}")

top_sale, top_name = ranking[0]

print(f"Top performer: {top_name} (Rs. {top_sale:,})")


print("\n Bonuses (5% for above-average sales):")
for name, sales in ranking:
    if sale > average:
        bonus = sale * 5/100
        print(f"{name:<8} Rs. {bonus:>8,.2f}")



#Student Report

students =[
    {"name":"Binod", "marks": 78},
    {"name":"Lalit", "marks": 23},
    {"name":"Mina", "marks": 55},
]
total = 0
for s in students:
    total += s["marks"]
    if s["marks"] >= 40:
        print(f"{s['name']} passed with {s['marks']}")
    
average=total/len(students)

print(f"Class Average is : {average:.2f}")

