n=int(input("enter n:"))
count=0
for i in range(1,n+1):
    if i%5==0 or i%3==0:
        count=count+1
print(count)