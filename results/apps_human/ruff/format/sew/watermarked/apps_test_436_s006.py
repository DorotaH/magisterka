n = int(input())
a = list(map(int, input().split()))

sol = [1]
s = a[0]

for i in range(1, n):
    if 2 * a[i] <= a[0]:
        sol.append(1 + i)
        s += a[i]
if not s > sum(a) // 2:
    print(0)
else:
    print(len(sol))
    print(*sol)
