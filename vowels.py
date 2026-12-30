#Given a string, write a program to count and print the total number of vowels 
# (a, e, i, o, u) present in the string. Consider both uppercase and lowercase vowels.




l=["apple","Ant","ball","cat","dog","lion","Email","umberla"]
count=0
l1=[]
for i in range(0,len(l)):
    l1=l[i]

    if l1[0]=="a" or l1[0]=="A" or l1[0]=="e" or l1[0]=="E" or l1[0]=="i" or l1[0]=="I" or l1[0]=="o" or l1[0]=="O" or l1[0]=="u" or l1[0]=="U":
        count=count+1
print(count)