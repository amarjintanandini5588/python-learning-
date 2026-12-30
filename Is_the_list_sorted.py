n=list(map(int,input("enter numbers:").split()))
is_sorted=True
for i in range(len(n)-1):
    if n[i]>n[i+1]:
        is_sorted=False
        break
if is_sorted is True:
    print("sorted")
else:
    print("not sorted")
  

        