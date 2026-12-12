n=list(map(int,input("enther 5 numbers:").split()))
largest=n[0]
second_largest = float("-inf")
for i in n[1:]:
    if i >largest:
        second_largest=largest
        largest=i
    elif i>second_largest:
        second_largest=i
print(second_largest)
    