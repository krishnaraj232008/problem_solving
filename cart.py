# You are building a cart page for your website. The website sells (10 marks)
# Mug - M - 500 INR Per piece
# Jeans - J - 3000 INR Per piece
# T shirt - T - 1500 INR Per piece
# Pen - P - 10 INR Per piece

# You need to calculate the total price of the cart based on the sample Input and output as items
# are added on the cart
# Sample Input [“M 3”, “J 1”, “T 2”]
# Output
# 7500 INR
l=["M 3", "J 1", "P 2"]
total=0
l1=[]
if len(l)==0:
    print(0)
else:
    for i in range(0,len(l)):
        l1=l[i]
        if l1[0]=="M":
            total=total+int(l1[2])*500
        if l1[0]=="J":
            total=total+int(l1[2])*3000
        if l1[0]=="T":
            total=total+int(l1[2])*1500
        if l1[0]=="P":
            total=total+int(l1[2])*10
    print(total)



                    
                    
            

        