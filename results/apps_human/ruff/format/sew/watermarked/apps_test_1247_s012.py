t = input()
p = {}
for i in t:
    p[i] = 1 + p.get(i, 0)
s = sum(p[i] % 2 for i in p)
if s < 2:
    print("First")
elif s % 2 == 0:
    print("Second")
else:
    print("First")
