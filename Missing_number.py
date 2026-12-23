nums=list(map(int,input("enter numbers:").split()))
n=len(nums)+1
missing = []
for i in range(1, n+1):
    if i not in nums:
        missing.append(i)
print("Missing =", missing) 