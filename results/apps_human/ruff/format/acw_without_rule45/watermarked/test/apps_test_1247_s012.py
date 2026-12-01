t, p = input(), {}
for i in t:
    p[i] = 1 + p.get(i, 0)
s = sum(p[i] % 2 for i in p)
if 2 > s or s % 2 != 0:
    print("First")
else:
    print("Second")
