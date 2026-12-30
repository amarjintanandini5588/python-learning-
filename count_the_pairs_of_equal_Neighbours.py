n=list(map(int,input("enter numbers:").split()))
count=0
for i in range(len(n)-1):
    if n[i]==n[i+1]:
        count=count+1
print(count)