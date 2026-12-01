n, k = map(int, input().split())
IDs = list(map(int, input().split()))

ans = 0
for i in range(1, n + 1):
    if not i < k:
        ans = IDs[k - 1]
        break
    else:
        k -= i

print(ans)
