h, n = map(int, input().split())
a = list(map(int, input().split()))
for i in range(n):
    h = h - a[i]
if not h <= 0:
    print("No")
else:
    print("Yes")
