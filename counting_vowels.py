n=input("enter string :")
count=0
for i in n:
    if i in "aeiou":
        count=count+1
print("vowels:",count)