l=[10,30,40,50,60,70,90,30]
sum=0
a=30
b=90
if len(l)==0:
    print("INVALID")
else:
    for i in range(0,len(l)):
        if l[i]>a and l[i]<b:
            sum=sum+l[i]


print(sum)