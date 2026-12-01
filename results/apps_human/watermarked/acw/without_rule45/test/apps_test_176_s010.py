k, l, r = map(int, input().split())
p = l // k
if (0 < l % k):
    p += 1
l = k * p
o = (r - l) // k + 1
if (l > r):
    o = 0
print(o)
