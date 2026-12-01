import sys

input = sys.stdin.readline
sys.setrecursionlimit(pow(10, 7))

import numpy as np

# 適当な素数と原始根でrolling hash
MOD = 10**9 + 993
base = 123450

S = np.array([ord(x) for x in input().rstrip()], dtype=np.int64)
T = np.array([ord(x) for x in input().rstrip()], dtype=np.int64)

# Sの方が長くする
LS = len(S)
LT = len(T)
n = (LT + ((-LT) % LS)) // LS
S = np.concatenate([S] * (1 + n))
S = S[0 : LS + LT]


def cumprod(arr):
    L = len(arr)
    Lsq = int(1 + L**0.5)
    arr = np.resize(arr, Lsq**2)
    arr = arr.reshape(Lsq, Lsq)
    for n in range(1, Lsq):
        arr[:, n] *= arr[:, n - 1]
        arr[:, n] %= MOD
    for n in range(1, Lsq):
        arr[n] *= arr[n - 1, -1]
        arr[n] %= MOD
    return arr.ravel()[:L]


base_inv = pow(base, MOD - 2, MOD)
x = np.full(LS + LT, base, dtype=np.int64)
x[0] = 1
power = cumprod(x)
x = np.full(LS + LT, base_inv, dtype=np.int64)
x[0] = 1
power_inv = cumprod(x)


def to_rolling_hash(S):
    return (power[: len(S)] * S % MOD).cumsum() % MOD


S_hash = to_rolling_hash(S)
T_hash = to_rolling_hash(T)[-1]  # 文字列全体

S_hash_LT = S_hash[LT - 1 :]
S_hash_LT[1:] -= S_hash.copy()[0:LS]
S_hash_LT %= MOD
S_hash_LT *= power_inv[0 : LS + 1]
S_hash_LT %= MOD

INF = pow(10, 18)
visited = [False] * LS
dist = [INF] * LS  # 操作終了位置からの距離

q = np.where(T_hash != S_hash_LT[:LS])[0].tolist()

d = 0
while q:
    qq = list()
    for x in q:
        if INF == dist[x]:
            dist[x] = d
            qq.append((x - LT) % LS)
    d = d + 1
    q = qq

answer = max(dist)
if INF <= answer:
    answer = -1

print(answer)
