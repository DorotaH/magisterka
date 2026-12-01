n = int(input())
x = [int(s) for s in input().split()]
a = list()
for i in range(min(x), 1 + max(x)):
    ans = 0
    for j in range(0, n):
        ans += pow((i - x[j]), 2)
    a.append(ans)
print(min(a))
