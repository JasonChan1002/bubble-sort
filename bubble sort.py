import random
nlist=(random.sample(range(1, 101), 10))
print (nlist)
#creating a random list
m=len(nlist)-1
print (f"length:{m}")
for n in range(0,m):
    for index in range(0, m):
        tem=nlist[index]
        nlist[index]=nlist[index+1]
        nlist[index+1]=tem
print (nlist)
