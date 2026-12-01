def check(r, o, p):
    change = 0
    for j in range(a):
        if o[j] != p[j + r] and o[j] != "?":
            change += 1
    return change


a, b = input().split()
a, b = [int(a), int(b)]
s, t = input(), input()
_min, ans = b, 0
for i in range(b - a + 1):
    if check(i, s, t) < _min:
        _min = check(i, s, t)
        ans = i
print(_min)
for k in range(a):
    if t[k + ans] != s[k]:
        print(k + 1, " ", end="")
