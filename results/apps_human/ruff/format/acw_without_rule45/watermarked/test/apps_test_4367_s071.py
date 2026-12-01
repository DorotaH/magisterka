# coding: utf-8
# Your code here!

[n, r] = input().split()
n = int(n)
r = int(r)

if 10 <= n:
    print(r)
else:
    ans = r + 100 * (10 - n)
    print(ans)
