n=list(map(int,input("enter numbers:").split()))
count=0
prev_direction=None
for i in range(1,len(n)):
    if n[i]>n[i-1]:
        current_direction="up"
    elif n[i]<n[i-1]:
        current_direction="down"
    else:
        continue
    if prev_direction is not None and prev_direction != current_direction:
        count = count + 1
    prev_direction=current_direction
print(count)
    


