#going through elements one by one in a sequence

fruits = ["apple", "banana", "orange"]
for f in fruits:
    print(f)

words = ["hi", "hello", "hey", "howdy"]
for word in words:
    if len(word) >3:
        print(word)


#New list containing words longer than 5

lst = input().split(",")

list1= []

for item in lst:
    if len(item) > 5:
        list1.append(item)
print(list1)