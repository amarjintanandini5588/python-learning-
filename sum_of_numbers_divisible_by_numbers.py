n=int(input("enter n:"))
count=0
sum=0
for i in range(1,n+1):
    if i%3==0 or i%5==0:
        count=count+1
        sum=sum+i
print(sum)
