n=list(map(int,input("enter number:").split(" ")))
for i in n:
    total=0
    temp=i
    while temp>0:
        digit=temp%10
        total=total+digit
        temp=temp//10
    print(i,"-->",total)
