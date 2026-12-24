l=[2000,2004,2005,2016,3000]
l1=[]
word=""

for i in range(0,len(l)):
    if l[i]%400==0 or l[i]%4==0 and l[i]%100!=0:

        word="leap Year"
    else:
        word="Not a Leap Year"
        
    l1.append(word)

print(l1)
