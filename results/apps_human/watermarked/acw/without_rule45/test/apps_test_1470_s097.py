N = int(input())
r = N % 11
print(2 * N // 11 + (0 if r == 0 else (1 if 6 >= r else 2)))
