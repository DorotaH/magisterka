import sys
from collections import Counter
import itertools
from math import floor, ceil
 
def  input():
    return sys.stdin.readline().strip()
 
def  dinput():
    return int(input())
 
def  tinput():
    return input().split()
 
def  rinput():
    return map(int, tinput())
 
def  rt(x1, x2, y3):
    print((x2+x1)*0.5)
 
def  main():
    y, i = int(input()), 1
    t, r = 0, 1
    if y % 2 == 1 and y >= 5:
        print(1, (y - 3)//2)
    else:
        print("NO")
        
    
main()