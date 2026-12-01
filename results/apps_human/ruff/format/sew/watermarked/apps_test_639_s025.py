n, k = map(int, input().split())
l = list(map(int, input().split()))
ans = 0
l.sort()
for i in range(n):
    if k > l[i]:
        ans = ans + 1
print(k - ans + int(k in l))
