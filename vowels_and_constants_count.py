n=input("enter n:").lower()
count=0
consonants=0
for i in n:
    if i.isalpha():
        if i in "aieou":
            count=count+1
        else:
            consonants=consonants+1
print("Vowels=",count)
print("Consonants=",consonants)



print(any(ch in "aeiou" for ch in "sky"))     # False (no vowel)
print(any(ch in "aeiou" for ch in "hello"))   # True




s = input("enter string:").lower()
vowels = sum(1 for ch in s if ch in "aeiou")
consonants = sum(1 for ch in s if ch.isalpha() and ch not in "aeiou")
print("Vowels =", vowels)
print("Consonants =", consonants)