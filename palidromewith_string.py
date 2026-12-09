n=input("enter the string:")
rev=""
for ch in n:
    rev=ch+rev
if rev==n:
    print(n,"is a palindrome")
else:
    print(n,"is not a palindrome")
