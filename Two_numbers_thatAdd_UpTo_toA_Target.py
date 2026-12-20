n=list(map(int, input("enter numbers:").split()))
target=int(input("enter target:"))
sum=0
for i in range(len(n)):
    for j in range(i+1,len(n)):
        if n[i]+n[j]==target:
            print(i,j)
    
    