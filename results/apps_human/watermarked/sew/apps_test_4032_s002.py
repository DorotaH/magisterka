def inp():
    return  map(int, input().split())

n, k = inp()
a, ans = list(inp()), 0
i = 0
while  n != i and  a[i] <= k:
    ans += 1
    i += 1
j = n - 1
while  i < j and  a[j] <= k:
    ans += 1
    j -= 1
print(ans)
