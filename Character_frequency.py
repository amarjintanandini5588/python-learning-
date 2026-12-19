n=input("enter string:")
count={}
for ch in n:
    if ch in count:
        count[ch] =count[ch]+1
    else:
        count[ch]=1
for ch in count:
    print(ch,":",count[ch])




