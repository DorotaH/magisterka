n, t = list(map(int, input().split()))
s = list(map(int, input().split()))

if sum(s) + 10 * (len(s) - 1) > t:
    print(-1)
else:
    print((2 * (len(s) - 1)) + (t - sum(s) - 10 * (len(s) - 1)) // 5)
