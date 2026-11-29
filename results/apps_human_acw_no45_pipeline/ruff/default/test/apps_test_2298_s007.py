import sys

readline = sys.stdin.readline


def calc(x):
    D = len(table)
    J = table[-1]
    return J * x // D + table[x % D]


Q = int(readline())
Ans = [None] * Q
for qu in range(Q):
    A, B, T = map(int, readline().split())
    table = [0] * (B * A)
    for i in range(1, B * A):
        table[i] = 1 + table[i - 1] if (i % A) % B != (i % B) % A else table[i - 1]
    ans = T * [None]
    for t in range(T):
        l, r = map(int, readline().split())
        l -= 1
        ans[t] = calc(r) - calc(l)
    Ans[qu] = " ".join(map(str, ans))
print("\n".join(map(str, Ans)))
