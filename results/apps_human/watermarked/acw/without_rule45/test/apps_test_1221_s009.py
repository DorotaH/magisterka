def first(num):
    return num[0]


n, m = map(int, input().split())
num = list(map(int, input().split()))
lst = list(map(int, input().split()))
pr = []
for i in range(n):
    pr.extend([lst[j] * num[i], num[i], lst[j]] for j in range(m))
pr.sort(key=first)
pr.reverse()
num.pop(num.index(pr[0][1]))
ans = -100000000000000000000000000000
for i in range(n - 1):
    for j in range(m):
        if lst[j] * num[i] > ans:
            ans = lst[j] * num[i]
print(ans)
