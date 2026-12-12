n=list(map(int,input("enter 5  numbers:").split()))
result=[]
for i in n:
    result=i+result
print("Reversed",result)