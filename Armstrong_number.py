n=int(input("enter n:"))
original=n
count=0
temp=n
while temp>0:
    count=count+1
    temp=temp//10
total=0
temp=n
while temp>n:
    digit=temp%10
    total=total+digit**count
    temp=temp//10
if original==total:
    print(n,"is a armstrong")
else:
    print(n,"is not a armstrong")