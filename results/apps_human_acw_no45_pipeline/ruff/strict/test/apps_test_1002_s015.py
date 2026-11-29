a = list(map(int, input().split()))
n = a[0]
d = a[1]
s = 0
gg = list(map(int, input().split()))
s = sum(gg)
if s + 10 * (n - 1) > d:
    print("-1")
else:
    print(2 * (n - 1) + (d - (s + 10 * (n - 1))) // 5)
