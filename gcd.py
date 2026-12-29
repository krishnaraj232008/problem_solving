n=int(input("Enter a first  number"))
n2=int(input("Enter a second number"))
n3=int(input("Enter a third number"))
high=0
gcd=0
if n>n2 and n>n3:
    high=n
elif n2>n3 and n2>n :
    hign=n2
else:
    high=n3
for i in range(high,0,-1):
    if n%i==0 and n2%i==0 and n3%i==0:
        gcd=i
        break
print(gcd)
