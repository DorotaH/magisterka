n, p = map(int, input().split())
rate = p + 100 * (10 - n) if 10 > n else p
print(rate)
