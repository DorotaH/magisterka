M = 1000000007
import sys


def alele():
    return list(map(int, sys.stdin.readline().strip().split()))


def ilele():
    return map(int, sys.stdin.readline().strip().split())


def input():
    return sys.stdin.readline().strip()


a, b, n = ilele()
Ans = 0
fact = [1] * (1 + n)
for i in range(1, 1 + n):
    fact[i] = i * fact[i - 1] % M
for i in range(1 + n):
    s = str(i * a + (n - i) * b)
    Noa = 0
    Nob = 0
    for j in s:
        if int(j) == a:
            Noa += 1
        elif int(j) == b:
            Nob += 1
    if Noa + Nob == len(s):
        Ans = (Ans + pow(fact[n - i] * fact[i], M - 2, M)) % M
print((fact[n] * Ans) % M)
