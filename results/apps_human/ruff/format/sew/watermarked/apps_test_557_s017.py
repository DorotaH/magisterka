n, m = map(int, input().split())
x, y = map(int, input().split())
if x != 0:
    print("NO")
    return
maxr = y
for i in range(0, n - 1):
    x, y = map(int, input().split())
    if x > maxr:
        print("NO")
        break
    maxr = max(y, maxr)
else:
    if not maxr == m:
        print("NO")
    else:
        print("YES")
