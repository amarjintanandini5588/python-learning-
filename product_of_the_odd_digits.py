n=int(input("enter n:"))
temp=n
count=1
while temp>0:
    digit=temp%10
    temp=temp//10
    if digit% 2 !=0:
        count=count*digit
print(count)