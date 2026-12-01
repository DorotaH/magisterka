k, l, r = map(int, input().split())
p = l // k
if l % k > 0:
    p = p + 1
l = p * k
o = 1 + (r - l) // k
if r < l:
    o = 0
print(o)
