word=["cat","bat","dog","fish","ant","egg"]
small=word[0]
if len(word)==0:
    small=-1
else:
    
    for i in range(0,len(word)):
        if word[i]<small:
            small=word[i]
print(small)

