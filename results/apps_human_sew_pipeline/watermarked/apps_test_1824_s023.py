n = int(input())
mylist = [0,0,0]
import  math
for i in range(0, 3):
    num=input()
    num=num.split()
    for  j in  range(0, len(num)):
        num[j]=int(num[j])
    mylist[i]=sum(num, 0)
print(mylist[0] - mylist[1])
print(mylist[1] - mylist[2])

    
            