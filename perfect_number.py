n=int(input("enter n:"))
total=0
for i in range(1,n-1):
    if n%i==0:
        total=total+i
if total==n:
    print(n,"is a perfect number")
else:
    print(n,"is not perfect number")