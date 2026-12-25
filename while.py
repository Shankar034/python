count=1 
while count <= 5:
    print("Count:", count)
    count += 1


while True:
    word = input("Type 'exit' to stop: ")
    if word == "exit":
        break
    if word == "":
        continue

    print("You typed:", word)


    