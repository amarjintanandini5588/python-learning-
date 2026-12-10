n=list(map(int,input("enter 5 values:").split()))
even=0
odd=0
for i in n:
    if i%2==0:
        even=even+1
    else:
        odd=odd+1
print("Even=",even)
print("Odd=",odd)