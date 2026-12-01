n, m = map(int, input().split())
mi, ts = 100000000000000, ""


def num_d(a, b):
    t = 0
    for x in range(0, len(a)):
        if b[x] != a[x]:
            t += 1
    return t


s, t = input(), input()
for x in range(0, m - n + 1):
    d = num_d(s, t[x : x + n])
    if d < mi:
        mi, ts = d, t[x : x + n]
print(mi)
for x in range(0, n):
    if s[x] != ts[x]:
        print(x + 1, end=" ")
