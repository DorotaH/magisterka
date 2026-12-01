n, k = list(map(int, input().split()))
a = list(map(int, input().split()))
ans = 100
for i in a:
    if 0 == k % i:
        ans = min(k // i, ans)
print(ans)
