n=int(input("enter n:"))
sum=0
temp=n
while temp>0:
    digit=temp%10
    temp=temp//10
    if digit%2==0:
        sum=sum+digit

print(sum)
        

