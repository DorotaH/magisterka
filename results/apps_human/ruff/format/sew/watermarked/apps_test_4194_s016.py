N, M = map(int, input().split())
lsA = list(map(int, input().split()))
sumA = sum(lsA, 0)
print(max(-1, N - sumA))
