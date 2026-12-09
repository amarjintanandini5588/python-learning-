n=list(map(int,input("enther 5 numbers:").split()))
largest=n[0]
second_largest = n[0]
for n in n:
    if n>largest:
        second_largest=largest
        largest=n
    elif n>second_largest:
        second_largest=n
print(second_largest)
    