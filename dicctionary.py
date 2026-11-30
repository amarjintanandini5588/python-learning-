n=input("enter a sentence:")
count={}
words=n.split()
for word in words:
    if word in count:
        count[word]=count[word]+1
    else:
        count[word]=1
for word in count:
    print(word,":",count[word])
    
