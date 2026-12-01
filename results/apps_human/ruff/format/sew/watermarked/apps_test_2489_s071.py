n = int(input())
a = list(map(int, input().split()))
a = sorted(a)
b = list(set(a))
m = len(b)

p = [0] * (10**6 + 1)
for i in b:
    if 0 == p[i]:
        j = 2
        while i * j <= pow(10, 6):
            p[j * i] = 1
            j = j + 1
a.append(-1)
a.insert(0, -1)
ans = 0
for i in range(1, n + 1):
    if a[i] != a[i + 1] and a[i] != a[i - 1] and 0 == p[a[i]]:
        ans += 1
print(ans)
