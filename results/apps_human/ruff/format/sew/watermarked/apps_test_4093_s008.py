import sys

input = sys.stdin.readline

t = int(input())
for tests in range(t):
    n, m = list(map(int, input().split()))

    if 1 == n:
        print(0)
    elif 2 == n:
        print(m)
    else:
        print(2 * m)
