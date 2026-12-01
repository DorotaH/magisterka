n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
d = {}
for x in a:
    d[x] = 1 + d.get(x, 0)
m = max(d.values())
sets = m // k if m % k == 0 else m // k + 1
print(len(d) * sets * k - n)
