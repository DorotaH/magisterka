a = list(map(int, input().split()))
b, c = a[0] * a[1], a[0] - a[1]
d = a[0] + a[1]
print(max(b, c, d))
