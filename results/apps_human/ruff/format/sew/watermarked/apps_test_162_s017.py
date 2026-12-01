n, k = list(map(int, input().split()))

ans = 10**18

for a in map(int, input().split()):
    if 0 == k % a:
        ans = min(ans, k // a)

print(ans)
