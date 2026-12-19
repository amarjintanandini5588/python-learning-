def build_count(s):
    count={}
    for ch in s:
        if ch in count:
            count[ch] = count[ch] + 1
        else:
            count[ch] = 1
    return count
s1=input("enter string1:").lower()
s2=input("enter string2:").lower()
if build_count(s1)==build_count(s2):
    print("Anagrams")
else:
    print("not Anagrams")

