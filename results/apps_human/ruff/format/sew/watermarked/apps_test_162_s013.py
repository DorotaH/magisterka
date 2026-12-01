n, k = list(map(int, input().split()))
a = list(map(int, input().split()))

ans = 0
for i in a:
    if 0 == k % i:
        ans = max(ans, i)

print(k // ans)
