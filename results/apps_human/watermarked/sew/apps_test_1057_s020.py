import sys
from  fractions import  gcd
from  itertools import  groupby as  gb
from  itertools import  permutations as  perm
from  collections import  Counter as  C
from  collections import  defaultdict as  dd
sys.setrecursionlimit(10**5)

mod, n = 998244353, int(input())
s = input()
if  s == n*s[0]:
    print(n*(1+n)//2)
    return
g, gg = gb(s), gb(s[::-1])
a = 0
a_c,b_c = '',''
b = 0
for  k,v in  g:
    a = len(list(v))
    a_c = k
    break
for  k,v in  gg:
    b = len(list(v))
    b_c = k
    break
res = 0
if  a_c == b_c:
    res+=b * a
res += a + b + 1
print(int(res) % mod)
