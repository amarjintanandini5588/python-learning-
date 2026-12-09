n=list(map(int,input("enter 5 numbers:").split()))
largest=n[0]
for x in n:
    if x>largest:
        largest=x
print("Largest=",largest)
