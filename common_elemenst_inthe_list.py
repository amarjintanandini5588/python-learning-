n1=list(map(int,input("enter list 1:").split()))
n2=list(map(int,input("enter list 2:").split()))
common=[]
for i in n1:
    if i in n2:
        common.append(i)
print("Common:",common)

