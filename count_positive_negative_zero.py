n=list(map(int,input("enter 5 elements:").split())) 
pos=0
neg=0
zero=0
for i in n:
    if i<0:
        neg=neg+1
    elif i>0:
        pos=pos+1
        
    elif i==0:
        zero=zero+1
        
print("positive numbers:",pos)
print("negetive numbers:",neg)
print("Zero",zero)
        

