n=list(map(str,input("enter sentence:").split()))
result=" "
count=0
for i in n:
       if len(i)%2==0:
            count=count+1
print(count)
    