n, m = map(int, input().split())
c = list(map(int, input().split()))
d = list(map(int, input().split()))

ci = 0
di = ans = 0
for i in range(n):
    if m == di:
        break
    if d[di] >= c[i]:
        di = di + 1
        ans = ans + 1
print(ans)
