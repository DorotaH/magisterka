w, h = map(int, input().split())
p = 998244353
k = 1
for _ in range(h + w):
    k = (2 * k) % p
print(k)
