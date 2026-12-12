n=input("enter sentence:")
word=n.split()
longest=word[0]
for i in word:
    if len(i)>len(longest):
        longest=i
print(longest)