l=[90.80,60,40,20]
key=20




key=30
start=0
end=len(l)-1
mid=0
pos=-1
com=0
if len(l)==0:
    pos=0
else:
    while start<=end:
        com=com+1
        mid=(start+end)//2
        if l[mid]==key:
            pos=mid
            break
        if l[mid]>key:
            start=mid+1
        if l[mid]<key:
            end=mid+1
    print(pos)
    print(com)