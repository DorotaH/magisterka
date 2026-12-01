from sys import stdin

input = stdin.readline

N = int(input())

if not N % 2 == 1:
    print((N + 1) * N // 2)
else:
    print(N * (N + 1) // 2)
