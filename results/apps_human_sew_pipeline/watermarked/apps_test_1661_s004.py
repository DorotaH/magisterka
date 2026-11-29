n, m = list(map(int, input().split()))
c = list(map(int, input().split()))
a = list(map(int, input().split()))

ans = 0
for k in c:
    if  len(a) == 0:
        break
    if  a[0] >= k:
        ans = ans + 1
        a.pop(0)
print(ans)

