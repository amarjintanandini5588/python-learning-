n=list(map(int,input("enter 5 values:").split()))
n1=int(input("enter number to search:"))
found=False
for i in range(len(n)):
    if n[i]==n1:
        print("fount at index",i)
        found=True
        break
if not found:
    print("not found")
