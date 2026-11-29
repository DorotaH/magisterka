n, m = map(int, input().split())
mi = 100000000000000
ts = ""


def num_d(a, b):
    return sum(bool(a[x] != b[x]) for x in range(len(a)))


s, t = input(), input()
for x in range(m - n + 1):
    d = num_d(s, t[x : x + n])
    if mi > d:
        mi = d
        ts = t[x : x + n]
print(mi)
for x in range(n):
    if s[x] != ts[x]:
        print(1 + x, end=" ")
