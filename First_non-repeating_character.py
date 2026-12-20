def build_count(s):
    count={}
    for ch in s:
        if ch in count:
            count[ch]=count[ch]+1
        else:
            count[ch]=1
    return count
found=False
s=input("enter string:")
count=build_count(s)
for ch in s:
    if count[ch]==1:
        print(ch)
        found=True
        break
if not found:
    print("None")
