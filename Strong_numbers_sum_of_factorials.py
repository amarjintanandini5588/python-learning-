n=int(input("enter n:"))
fact=1
total=0
original=n
while original>0:
    digit=original%10
    f=1
    for i in range(1,digit+1):
        f=f*i
    total=total+f
    original=original//10
if n==total:
    print(n,"is a strong number")
else:
    print("not a strong number")

    