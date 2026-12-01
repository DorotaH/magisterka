n, m = map(int, input().split())
a = []
s = ""
for i in range(0, n):
    a.append(input())
    s += a[i]

s1 = ""
for i in range(0, m):
    for j in range(n):
        s1 += a[j][i]
f, f1 = True, True
v = []
v1 = []

if not s[0 : n * m // 3] == s[0] * (n * m // 3):
    f = False
else:
    v.append(s[0])
if not s1[0 : n * m // 3] == s1[0] * (n * m // 3):
    f1 = False
else:
    v1.append(s1[0])


if not s[n * m // 3 : n * m // 3 * 2] == s[n * m // 3] * (n * m // 3):
    f = False
else:
    v.append(s[n * m // 3])

if not s1[n * m // 3 : n * m // 3 * 2] == s1[n * m // 3] * (n * m // 3):
    f1 = False
else:
    v1.append(s1[n * m // 3])


if not s[n * m // 3 * 2 : n * m] == s[n * m // 3 * 2] * (n * m // 3):
    f = False
else:
    v.append(s[n * m // 3 * 2])
if not s1[n * m // 3 * 2 : n * m] == s1[n * m // 3 * 2] * (n * m // 3):
    f1 = False
else:
    v1.append(s1[n * m // 3 * 2])

v.sort()
v1.sort()
# print(v,v1)
if f and v == ["B", "G", "R"]:
    print("YES")
elif f1 and v1 == ["B", "G", "R"]:
    print("YES")
else:
    print("NO")
