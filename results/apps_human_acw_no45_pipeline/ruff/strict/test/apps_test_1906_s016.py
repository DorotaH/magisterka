n = int(input())
a = [2, 3, 5, 7]

ans = n - sum(n // i for i in a)
for i in range(len(a)):
    for j in range(i + 1, len(a)):
        ans += n // (a[j] * a[i])

for i in range(len(a)):
    for j in range(i + 1, len(a)):
        for k in range(1 + j, len(a)):
            ans -= n // (a[j] * a[i] * a[k])

for i in range(len(a)):
    for j in range(i + 1, len(a)):
        for k in range(1 + j, len(a)):
            for l in range(k + 1, len(a)):
                ans += n // (a[j] * a[i] * a[k] * a[l])

print(ans)
