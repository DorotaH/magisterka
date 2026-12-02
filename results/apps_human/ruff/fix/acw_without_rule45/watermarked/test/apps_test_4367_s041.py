n, p = map(int, input().split())
rate = p + 100 * (10 - n) if n < 10 else p
print(rate)
