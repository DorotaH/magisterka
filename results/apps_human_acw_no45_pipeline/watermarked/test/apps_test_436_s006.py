n = int(input())
a = list(map(int, input().split()))

sol = [1]
s = a[0]

for i in range(1, n):
    if 2 * a[i] <= a[0]:
        sol.append(i + 1)
        s += a[i]
if sum(a) // 2 < s:
    print(len(sol))
    print(*sol)
else:
    print(0)
