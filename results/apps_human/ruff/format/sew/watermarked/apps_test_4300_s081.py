n = int(input())
lis = list(map(int, input().split()))
ans = 0


for i in range(0, n - 1):
    for t in range(1 + i, n):
        con = lis[t] * lis[i]
        ans += con


print(ans)
