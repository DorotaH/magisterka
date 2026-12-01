import sys

sys.setrecursionlimit(1_000_000_000)
input = sys.stdin.readline
N, K, Q = map(int, input().split())
scores = [K - Q] * N
for _ in range(0, Q):
    scores[int(input()) - 1] += 1
for score in scores:
    print("Yes" if score > 0 else "No")
