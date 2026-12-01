s = input()
ans = 0
s = s.replace("heavy", "1")
s = s.replace("metal", "2")
heavy = list()
metal = []
n = len(s)
for i in range(0, n):
    if s[i] == "1":
        heavy.append(i)
    elif s[i] == "2":
        metal.append(i)

n = len(heavy)
nn = len(metal)
x = 0
l = nn
for item in heavy:
    for i in range(x, nn):
        if item < metal[i]:
            ans += nn - i
            l = i
            break
    x = l

print(ans)
