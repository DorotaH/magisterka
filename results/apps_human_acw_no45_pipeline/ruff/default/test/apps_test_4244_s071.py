n = int(input())
x = [int(s) for s in input().split()]
a = []
for i in range(min(x), 1 + max(x)):
    ans = sum((i - x[j]) ** 2 for j in range(n))
    a.append(ans)
print(min(a))
