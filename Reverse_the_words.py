n=list(map(str,input("enter sentence:").split()))
result=" "
print(" ".join(n[::-1]))



for i in n:
    result=i+" "+result
print("Result:",result.strip())