import sys

input = sys.stdin.readline
sys.setrecursionlimit(10**7)
import numpy as np

N, K = map(int, input().split())

# ある線を、左にまたぐ数の集合、右にまたぐ数の集合など

MOD = 10**9 + 7

dp = np.zeros(
    (N + 1, N * N + 1), dtype=np.int64
)  # ある線をまたぐ（左右）個数、これまでの合計点、場合の数
dp[0, 0] = 1
for n in range(1, 1 + N):
    prev = dp
    dp = np.zeros_like(prev)
    for m in range(0, N):
        dp[m, m:] += prev[m, 0 : N * N + 1 - m]  # その点を不動点にしてそのまま
        dp[m, m:] += prev[m, : N * N + 1 - m] * m  # どれかをそこに留めてのこりを右に
        dp[1 + m, 1 + m :] += (1 + m) * prev[
            m, 0 : N * N - m
        ]  # その点ごと全部右に。左に流す方をどれか残す
        dp[m, m:] += prev[m, : N * N + 1 - m] * m  # xを左に、左から来たのは全て右に
        dp[m, m:] += (1 + m) * prev[
            1 + m, 0 : N * N + 1 - m
        ]  # その点ごと全部右に。左に流す方をどれか残す
    dp %= MOD

answer = 0 if K & 1 else dp[0, K // 2]

print(answer)
