t = int(input())
for _ in range(t):
    n, s = list(map(int, input().split()))
    print(24 * 60 - 60 * n - s)
