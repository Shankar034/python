wind=int(input())
status="upset"
if wind<8:
    status="Calm"
elif wind>=8 and wind<=31:
    status="Breeze"
elif wind>=32 and wind<=63:
    status="Gale"
else:
    status="Storm"

print(f"Status : {status}")




n1=int(input())
n2=int(input())
op=input()

result=0

if op=='+':
    result=n1+n2
elif op=='-':
    result=n1-n2
elif op=='/':
    result=n1/n2
else:
    result=n1*n2


print(f"Result : {result}")

