xxx = list(map(int, input().split()))
ans = 0
for i in range(5):
    if 0 == xxx[i]:
        ans = 1 + i
print(ans)
