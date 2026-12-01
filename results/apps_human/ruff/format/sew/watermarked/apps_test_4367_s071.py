# coding: utf-8
# Your code here!

[n, r] = input().split()
n = int(n)
r = int(r)

if not n >= 10:
    ans = r + 100 * (10 - n)
    print(ans)
else:
    print(r)
