n, t = list(map(int, input().split()))
s = list(map(int, input().split()))

if not sum(s) + (len(s) - 1) * 10 > t:
    print(((len(s) - 1) * 2) + (t - sum(s) - (len(s) - 1) * 10) // 5)
else:
    print(-1)
