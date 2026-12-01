n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
ans = 0
for item in a:
    if 0 == k % item:
        ans = max(ans, item)
print(k // ans)
