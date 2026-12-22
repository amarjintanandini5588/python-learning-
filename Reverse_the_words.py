n=list(map(str,input("enter sentence:").split()))
result=" "
for i in n:
    result=i+" "+result
print("Result:",result.strip())