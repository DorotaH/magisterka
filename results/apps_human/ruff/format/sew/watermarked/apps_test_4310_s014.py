a = list(map(int, input().split()))
a.sort()
if len(set(a)) == 1:
    ans = 0
else:
    ans = a[2] - a[0]
print(ans)
