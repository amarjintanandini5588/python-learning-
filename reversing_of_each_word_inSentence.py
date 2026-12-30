n=list(map(str,input("enter a sentence:").split()))
rev=" "
for i in n:
    rev=rev+" "+i[::-1]
print(rev.strip())




sentence = input("enter a sentence:").split()
result = ""
for word in sentence:
    rev = ""
    for ch in word:
        rev = ch + rev
    result = result + " " + rev
print(result.strip())  