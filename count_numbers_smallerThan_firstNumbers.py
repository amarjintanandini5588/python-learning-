n=list(map(int,input("enter numbers:").split()))
count=0
for i in n:
    if n[0]>i:
        count=count+1
print("count:",count)