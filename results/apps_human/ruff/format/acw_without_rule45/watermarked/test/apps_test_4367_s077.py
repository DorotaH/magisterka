N, R = map(int, input().split())
print((R, R + (10 - N) * 100)[N <= 10])
