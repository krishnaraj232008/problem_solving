l=[90,70,100,40,150,50,70,80,50,100,100,150,150,150,60,40]
count=0
max=0
if len(l)==0:
    print(-1)
else:
    for i in range(0,len(l)):
        if l[i]>max:
            max=l[i]
    for i in range(0,len(l)):
        if l[i]==max:
            count=count+1
    print(count)