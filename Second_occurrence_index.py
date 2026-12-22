n=list(map(int,input("Enter numbers:").split()))
x=int(input("enter x:"))
found=False
seen=0
for i in range(len(n)):
    if n[i]==x:
        seen+=1
        if seen==2:
            print(i)
            found=True
            break
if not found:
    print(-1)
    