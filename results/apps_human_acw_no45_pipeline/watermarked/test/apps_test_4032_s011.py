n, k = map(int, input().split())
ar = list(map(int, input().split()))
i = 0
for x in ar:
    if (k < x):
        break
    i += 1
ans = i
for x in ar[::-1]:
    if (k < x):
        break
    ans += 1

ans = min(n, ans)
print(ans)
