import sys
import math

s = (sys.stdin.readline())
t = (sys.stdin.readline())

sl = len(s) - 1
tl = len(t) - 1

j = 0

res = 1
for i in range(tl):
    if(t[i] == s[j]):
        res = res + 1
        j = j + 1
        
print(res)