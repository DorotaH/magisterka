import math

b = input()
c = [b[i] for i in range(len(b))]
# a = list(map(int,input().split()))
# b = list(map(int,input().split()))
# s=int(input())

f = input()
t = [f[i] for i in range(len(f))]
d = [c[-(i + 1)] for i in range(len(c))]
if d == t:
    print("YES")
else:
    print("NO")
