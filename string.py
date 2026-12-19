text=" Franshi Starter Shop "
print(len(text))        #24, the number of characters
print(text.strip())     #Removes spaces of both ends
print(text.upper())     #CAPITALS
print(text.lower())     #small letters
print(text.title())     #Each Word Capitalized
print(text.replace("Shop","Store"))
print("Shop" in text)   #True
print(text.strip().split()) #['Franshi', 'Starter', a list of words ]



word="Python"
print(word[0])          #P (counting starts at 0)
print(word[-1])         #n (-1 is the last character)
print(word[0:3])        #Pyt (Start included, end not included)
print(word[2:])         #thon
print(word[::-1])       #nohthP (reversed)

parts = ["a","b","c"]
print("-".join(parts))  #a-b-c


