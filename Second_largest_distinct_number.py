n=list(map(int,input("enter numbers:").split()))
largest=n[0]
for x in n:
    if x>largest:
        largest=x
second=None
for x in n:
    if x!=largest:
        if second is None or x>second:
            second=x
if second is None:
    print("No second largest")
else:
    print("Second largest =", second)