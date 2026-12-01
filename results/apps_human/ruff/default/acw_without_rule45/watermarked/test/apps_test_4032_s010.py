# ===================================
# (c) MidAndFeed aka ASilentVoice
# ===================================
# import math
# import collections
# import string
# ===================================
n, k = [int(x) for x in input().split()]
q = [int(x) for x in input().split()]
l = 0
r = n - 1
ans = 0
while l <= r and (k >= q[l] or k >= q[r]):
    if l == r:
        ans += 1
        break
    if k >= q[l]:
        ans += 1
        l += 1
    if k >= q[r]:
        ans += 1
        r -= 1

print(ans)
