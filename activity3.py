words=['121','aed','wfd','454',"hph",'mnm','112123131']
ctr=0
lis=[]
for word in words:
    if len(word) > 1 and word[0] == word[-1]:
        ctr+=1
        lis.append(word)

print(lis)
print(ctr)