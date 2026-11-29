n , d = list(map(int, input().split()))
t = list(map(int, input().split()))

tot = sum(t)
limit = tot + 10 * (n - 1)

rest = d - limit

c = 0
#print(rest)
if limit > d:
    print(-1)
else:
    for _ in range(n - 1):
        c += 2

    c += (rest // 5)

    print(c)
