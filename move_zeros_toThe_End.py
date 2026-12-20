n=list(map(int,input("enter numbers:").split()))
non_zero=[]
zero=[]
for i in n:
    if i==0:
        zero.append(i)
    else:
        non_zero.append(i)
print(non_zero+zero)
