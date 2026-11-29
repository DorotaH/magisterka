n, x = list(map(int, input().split()))
a = list(map(int, input().split()))
ans = x
for i in range(n):
    if  x > a[i]:
        ans = ans - 1
    if  x == a[i]:
        ans = ans + 1
print(ans)