def first(num):
    return num[0]


n, m = map(int, input().split())
num = list(map(int, input().split()))
lst = list(map(int, input().split()))
pr = []
for i in range(n):
    for j in range(0, m):
        pr.append([lst[j] * num[i], num[i], lst[j]])
pr.sort(key=first)
pr.reverse()
num.pop(num.index(pr[0][1]))
ans = -100_000_000_000_000_000_000_000_000_000
for i in range(n - 1):
    for j in range(0, m):
        if lst[j] * num[i] > ans:
            ans = lst[j] * num[i]
print(ans)
