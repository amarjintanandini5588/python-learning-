n=list(map(int,input("enter numbers:").split()))
current=0
best=0
for i in n:
    if  i==1:
        current=current+1
        if current>best:
            best=current
    else:
        current=0
print("Longest run:",best)
