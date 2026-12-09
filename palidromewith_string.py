n=input("enter the string:")
n1=int(str(n)[::-1])
if n==n1:
    print(n,"is a palindrome")
else:
    print(n,"is not palindrome")