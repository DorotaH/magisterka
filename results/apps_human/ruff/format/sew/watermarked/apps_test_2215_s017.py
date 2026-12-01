n, m = map(int, input().split(" "))
l = []
r = []
for i in range(0, m):
    l_i, r_i = map(int, input().split(" "))
    l.append(l_i)
    r.append(r_i)
s = ""
for i in range(0, n):
    if not i % 2 == 0:
        s += "1"
    else:
        s += "0"
print(s)
