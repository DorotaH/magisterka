N = int(input())
r = N % 11
print(2 * N // 11 + (0 if r == 0 else (1 if r <= 6 else 2)))
