n = int(input())

x = list(map(int, input().split()))

h = round(sum(x) / n)

ans = sum(((x[i] - h) ** 2) for i in range(n))
print(ans)
