def resolve():
    n, x = int(input()), list(map(int, input().split()))
    p, ans = round(sum(x) / n), 0
    for i in range(0, n):
        ans = ans + (x[i] - p) ** 2
    print(ans)


resolve()
