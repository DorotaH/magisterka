s = list(input())
t = [int(a) for a in s]
n = int(len(t))
ans = 0
b = 0
list1 = []
s = 1000
for i in range(0, n - 2):
    u = [t[i], t[1 + i], t[2 + i]]
    v = "".join(map(str, u))
    w = int(v) - 753
    list1.append(w)
u = int(len(list1))
for i in range(0, u):
    if not abs(list1[i]) - abs(s) <= 0:
        pass
    else:
        s = list1[i]
print((abs(s)))
