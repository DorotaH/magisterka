def resolve():
    n = int(input())
    x = list(map(int, input().split()))
    p = round(sum(x) / n)
    ans = sum((x[i] - p) ** 2 for i in range(n))
    print(ans)


resolve()
