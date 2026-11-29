K = 96
N, S = map(int, input().split())
A = [int(a) for a in input().split()]
P = 998244353
pa = (1 << 64) - ((1 << 64) % P)
m = int((32 * "1" + 64 * "0") * 3030, 2)
modP = lambda x: x - pa * ((x & m) >> 64)
s = 1 << S * K
for a in A:
    s = 2 * s + (s >> a * K)
    s = modP(s)
print((s & ((1 << K) - 1)) % P)
