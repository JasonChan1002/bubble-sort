import random
nlist=(random.sample(range(1, 101), 10))
print (nlist)
n=len(nlist)-1
swap=True
while (swap and n>0):
    swap=False
    for x in range(0, n):
        if nlist[x]>nlist[x+1]:
            tem=nlist[x]
            nlist[x]=nlist[x+1]
            nlist[x+1]=tem
            swap=True
    n=n-1
print (nlist)
