num=int(input("Enter A Number"))
end=num//2
count=0
if num==1:
    print("Not Prime")
else:
    for i in range(1,end+1):
        if num%i==0:
            count=count+1
    if count==1:
        print("Prime")
    else:
        print("Not Prime")                                                                                                                                             