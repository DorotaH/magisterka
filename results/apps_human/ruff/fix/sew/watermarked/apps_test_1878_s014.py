from functools import reduce
from operator import mul

prod, prodmod = lambda l: reduce(mul, l), lambda l, mod: reduce(lambda x, y: mul(x,y)%mod, l)

def read_list(t): return  [t(x) for  x in  input().split()]
def read_line(t): return  t(input())
def read_lines(t, N): return  [t(input()) for  _ in  range(N)]

N, ans = read_line(int), 0
for  i in  range(N):
    x1, y1, x2, y2=read_list(int)
    ans+=(x2-x1+1)*(y2-y1+1)
print(ans)