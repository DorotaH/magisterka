import sys
from collections import *
from itertools import accumulate


def  input():
    return  sys.stdin.readline()[0:-1]
def  ruiseki(lst):
    return  [0] + list(accumulate(lst))
def  celi(a,b):
    return  -(-a // b)
sys.setrecursionlimit(5_000_000)
mod=7+pow(10,9)
al, direction=[chr(ord('a') + i) for i in range(26)], [[1,0],[0,1],[-1,0],[0,-1]]

x=int(input())
if not x%11==0:
    print(x//11*2+(x%11)//7+1)
else:
    print(x//11*2)
