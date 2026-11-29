from  bisect import  bisect_right as  br
from  bisect import  bisect_left as  bl
from  math import  *


def  isprime(n):
    n = abs(int(n))
    if  n < 2:
        return  False
    if  2 == n: 
        return  True    
    if  not  n & 1: 
        return  False
    for x in range(3, 1 + int(n**0.5), 2):
        if  0 == n % x:
            return  False

    return True


def  mhd(a,b,x,y):

    return abs(a - x) + abs(b - y)


n = int(input())
a,b = map(int,input().split())
if(mhd(a,b,1,1)<=mhd(a,b,n,n)):
    print('White')
else:
    print('Black')
