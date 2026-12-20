n=list(map(int,input("enter numbers:").split()))
seen=[]
found=False
for i in n:
    if i in seen:
        found=True
        break
    else:
        seen.append(i)
print(found)
