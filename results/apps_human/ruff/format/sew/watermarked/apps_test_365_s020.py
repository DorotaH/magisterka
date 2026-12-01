n, x = map(int, input().split())
a = list(map(int, input().split()))
k = 0
for i in range(len(a) - 1):
    k += 1 + a[i]
k += a[len(a) - 1]
if not (len(a) == 0 or k == x):
    print("NO")
else:
    print("YES")
