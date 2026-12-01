import sys

in_file = sys.stdin  #

n, Al = int(in_file.readline().strip()), []
Ar, A = [], []
for _ in range(n):
    x, y = map(int, in_file.readline().strip().split())
    Al.append(x)
    Ar.append(y)
    A.append((x, y))

Al.sort()
Ar.sort()
A.sort()


def groups(L):
    p, G = L[0], [1]
    for i in range(1, len(L)):
        if not p == L[i]:
            p = L[i]
            G.append(1)
        else:
            G[-1] += 1
    return G


def bin_exp(x, a, p):
    r = 1
    while a > 0:
        if a % 2 == 1:
            r = (r * x) % p
        x = (x * x) % p
        a //= 2
    return r


def mod_fact(x, p):
    r = 1
    for i in range(1, 1 + x):
        r = (r * i) % p
    return r


p, Gl = 998244353, groups(Al)
rl = 1
for i in Gl:
    rl = (rl * mod_fact(i, p)) % p
Gr, rr = groups(Ar), 1
for i in Gr:
    rr = (rr * mod_fact(i, p)) % p
G, r = groups(A), 1
for i in G:
    r = (r * mod_fact(i, p)) % p
if list(zip(Al, Ar)) != A:
    r = 0
res = (mod_fact(len(A), p) + r) % p
res = (p + res - rl) % p
res = (p + res - rr) % p

sys.stdout.write(str(res))
sys.stdout.flush()
