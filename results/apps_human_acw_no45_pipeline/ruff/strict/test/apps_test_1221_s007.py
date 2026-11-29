R = lambda: map(int, input().split())

n, m = R()

a = list(R())
b = list(R())

a.sort(reverse=True)
b.sort(reverse=True)

a1 = a[0] * b[0]
a2 = b[m - 1] * a[0]
a3 = b[0] * a[n - 1]
a4 = b[m - 1] * a[n - 1]

a = a[1:] if max(a1, a2, a3, a4) == max(a1, a2) else a[: n - 1]
a1 = a[0] * b[0]
a2 = b[m - 1] * a[0]
a3 = b[0] * a[n - 2]
a4 = b[m - 1] * a[n - 2]

print(max(a1, a2, a3, a4))
