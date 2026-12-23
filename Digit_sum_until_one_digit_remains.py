n=int(input("enter number:"))

while n>=10:
    total=0
    temp=n
    while temp>0:
        digit=temp%10
        total=total+digit
        temp=temp//10
    n=total
print("Result:",n)