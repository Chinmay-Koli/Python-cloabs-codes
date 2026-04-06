import math 
print(math.factorial(5))

t1=(2,5,7,8,9)
print(t1)
print(t1[2])
del t1


a = int(input("enetr a number"))
b = int(input("enetr a secoond number "))
c=0
for i in range(0,10):
    c=a+b
    print(c)
    a=b
    b=c


dic ={94:"akash",100:"aayush",98:"kanu",99:"swapnil",90:"chaituuu"}
d1=dict(sorted(dic.items()))
print(d1)