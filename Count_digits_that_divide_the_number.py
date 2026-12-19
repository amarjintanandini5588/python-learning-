n=int(input("enter n:"))
temp=n
count=0
while temp>0:
    digit=temp%10
    temp=temp//10
    if digit!=0 and n%digit==0:
        count=count+1
print(count)
