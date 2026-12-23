nums=list(map(int,input("enter numbers:").split()))
n=len(nums)+1
expected=0
for i in range(1,n+1):
    expected=expected+i
actual=0
for x in nums:
    actual=actual+x
print("Missing =",expected-actual)
    