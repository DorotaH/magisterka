N, R = list(map(int, input().split()))
print((R + (10 - N) * 100 if N < 10 else R))
