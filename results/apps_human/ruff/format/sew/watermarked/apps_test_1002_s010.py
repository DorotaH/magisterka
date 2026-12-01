n, d = map(int, input().split(" "))
ns = list(map(int, input().split(" ")))

if not d < sum(ns) + 10 * (len(ns) - 1):
    answer = (d - sum(ns)) // 5
    print(answer)
else:
    print(-1)
