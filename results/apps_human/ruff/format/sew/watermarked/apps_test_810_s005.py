from bisect import bisect_right, bisect_left


a, b, n = list(map(int, input().split()))

if b < a:
    a, b = b, a


u = 10 * a
v = 10 * b

x = a * n
y = b * n

t = [a, b]
d = b - a


while x > t[-1]:
    t = [j + u for j in t] + [j + v for j in t]

    u, v = 10 * u, 10 * v

if t[-1] < y:
    t += [j + u for j in t] + [j + v for j in t]


t, s = t[bisect_left(t, x) : bisect_right(t, y)], 0

m = 1000000007
f = [1] + [0] * n

p = list(range(x, y + 1, d))
k = 0


for i in range(1, n + 1):
    f[i] = (f[i - 1] * i) % m


for i in t:
    k = bisect_left(p, i)

    if p[k] == i:
        s += pow(f[n - k] * f[k], m - 2, m)


print(((s % m) * f[n]) % m)


# Made By Mostafa_Khaled
