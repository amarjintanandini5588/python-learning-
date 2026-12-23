n=list(map(str,input("enter sentence:").lower().split()))
result=" "
count=0
for i in n:
    if i[0] in "aeiou":
        count=count+1
print("Count=",count)
