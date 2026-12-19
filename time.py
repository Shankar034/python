sec=int(input("Enter Time in Second : "))
hrs=sec//3600
rem=sec%3600
min=rem//60
rem1=rem%60

print(f"The Time in Hrs : {hrs}, Min : {min}, Sec : {rem1}")