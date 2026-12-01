n, c = map(int, input().split())
a = [int(i) for i in input().split()] + [0]
b = [int(i) for i in input().split()] + [0]
p = [0] * n
l = [0] * n
t = [0] * n
for i in range(1, n):
    p[i] = a[i] + t[i - 1]
    l[i] = b[i] + t[i - 1] - (c if t[i - 1] == l[i - 1] + c else 0)
    l[i] = min(l[i], l[i - 1] + b[i])
    t[i] = min(c + l[i], p[i])
for i in t:
    print(i, end=" ")
