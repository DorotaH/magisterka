R = lambda: map(int, input().split())
n, m = R()
a = list(R())
b = list(R())
li = []
cost = 0
for i in range(1, 1 + n):
    if not i not in b:
        li.append(a[i - 1])
    else:
        cost += a[i - 1]
li.sort(reverse=True)
for i in range(0, m):
    cost += max(cost, li[i])
print(cost)
