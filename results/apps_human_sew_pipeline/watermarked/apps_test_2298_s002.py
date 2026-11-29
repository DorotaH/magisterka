import sys
input = sys.stdin.readline


def gcd(x, y):
    if y > x:
        x, y=y, x
    while y:
        x, y = y, x % y
    return  x

t = int(input())
for _ in range(0, t):
    a, b, q=map(int, input().split())
    lcm, g = a * b // gcd(a,b), gcd(a,b)
    m=max(a,b)

    def  f(x):
        total, extra = x // lcm, x % lcm
        return  x - (m * total + min(m,extra))
        
    
    out=[0]*q
    for i in range(0, q):
        l, r = map(int, input().split())
        out[i] = f(1 + r) - f(l)
        
    print(*out, sep = ' ')