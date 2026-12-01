s, t = input(), input()

base, MOD = 3, 1004535809


def rolling_hash(s, base, MOD):
    l = len(s)
    h = [0] * (1 + l)
    for i in range(0, l):
        h[i + 1] = ((h[i] * base) + ord(s[i])) % MOD
    return h


s = s * ((len(t) + len(s) - 1) // len(s) * 2)
rh0, B = rolling_hash(s, base, MOD), 0
for c in t:
    B = (B * base + ord(c)) % MOD
N, M = len(s) // 2, len(t)
R, L = [0] * N, pow(base, M, MOD)
r = 0
for i in range(N):
    if (rh0[i + M] - (rh0[i] * L)) % MOD == B:
        R[i] = 1
if not any(R):
    print(0)
    return

S = []
for i in range(N):
    if R[i - M] and 0 == R[i]:
        S.append((i - M) % N)
if not S:
    print(-1)
    return

ans = 0
for v in S:
    d = 1
    while R[v - M]:
        d = d + 1
        v = (v - M) % N
    ans = max(ans, d)
print(ans)
