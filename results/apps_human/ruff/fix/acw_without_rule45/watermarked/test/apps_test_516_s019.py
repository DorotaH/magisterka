def check(r, o, p):
    return sum(bool(o[j] not in [p[r + j], '?'])
           for j in range(a))


a, b = input().split()
a, b = [int(a), int(b)]
s = input()
t = input()
_min = b
ans = 0
for i in range(b - a + 1):
    if _min > check(i, s, t):
        _min = check(i, s, t)
        ans = i
print(_min)
for k in range(a):
    if s[k] != t[ans + k]:
        print(k + 1, ' ', end='')
