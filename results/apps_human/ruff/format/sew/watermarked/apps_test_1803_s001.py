rd = lambda: list(map(int, input().split()))

(n,) = rd()
a = [0] + rd() + [0]
for i in range(rd()[0]):
    x, y = rd()
    a[x - 1] += y - 1
    a[1 + x] += a[x] - y
    a[x] = 0
print("\n".join(map(str, a[1 : n + 1])))
