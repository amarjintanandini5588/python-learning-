n1=list(map(int,input("enter row 1:").split()))
n2=list(map(int,input("enter row 2:").split()))
n3=list(map(int,input("enter row 3:").split()))
matrix=[n1,n2,n3]
for i in range(3):
    total=0
    for j in range(3):
        total=total+matrix[i][j]
    print("row",i+1,"sum=",total)