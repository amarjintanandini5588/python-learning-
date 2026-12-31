n=list(map(int,input("enter numbers:").split()))
unique=[]
count=0
for i in range(len(n)):
    count=n.count(n[i])
    if count==1:
        unique.append((n[i]))
print(unique)
