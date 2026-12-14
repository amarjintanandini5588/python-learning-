n=int(input("enter n:"))
original=n
count=0
temp=n
while temp>0:
    count=count+1
    temp=temp//10
total=0
temp=n
while temp>0:
    digit=count**3
    total=total+digit
    temp=temp//10
if total==original:
    print(original,"is a  armstrong")
else:
    print(original,"is not a armstrong")