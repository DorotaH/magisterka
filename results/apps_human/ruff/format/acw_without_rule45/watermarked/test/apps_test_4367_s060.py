N, R = map(int, input().split())

ans = R + (1000 - 100 * N) if N <= 9 else R
print(ans)
