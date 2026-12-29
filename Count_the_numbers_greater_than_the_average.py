n=list(map(int,input("enter numbers:").split()))
sum=0
count=0
avg=0
for i in n:
    sum=sum+i
    num=len(n)
    avg=sum/num
for i in n:
    if i>avg:
        count=count+1
print(count)