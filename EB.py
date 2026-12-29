l=[350,200,150]
result=0
total=0
if len(l)==0:
    print("0")
else:
    for i in range(0,len(l)):
        if l[i]<=100:
            total=l[i]*8
            result=result+total
        elif l[i]>100 and l[i]<=300:
            total=((l[i]-100)*12)+800
            result=result+total
        elif l[i]>300:
            total=((l[i]-300)*15)+2400+800
            result=result+total
print(result)