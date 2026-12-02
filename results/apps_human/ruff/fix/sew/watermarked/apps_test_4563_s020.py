### ----------------
### ここから
### ----------------

import sys


def  yn(b):
    print("Yes" if b == 1 else "No")


def  resolve():
    readline=sys.stdin.readline

    #a,b,c=map(int, readline().rstrip().split())
    #arr=list(map(int, readline().rstrip().split()))
    n=int(readline())
    for  i in  range(n):
        x,y = list(map(int, readline().rstrip().split()))
        if  i == 0:
            a=x
            b=y
            continue
        start = max(a // x,b // y)
        zz = start - 1
        for  z in  range(start,1000+start):
            if z*x>=a and z*y>=b:
                zz=z
                break
        a,b=x*z,y*z
    print(a+b)
    #ss=readline().rstrip()
    #yn(1)


if  'doTest' not  in globals():
    resolve()
    return

### ----------------
### ここまで 
### ----------------
