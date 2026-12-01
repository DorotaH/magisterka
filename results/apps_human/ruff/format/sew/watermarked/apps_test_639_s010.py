n, x = map(int, input().split())
A = list(map(int, input().split()))
c = 0
ans = 0
for i in A:
    if x > i:
        c = c + 1
    if x == i:
        ans = ans + 1
ans += x - c
print(ans)
