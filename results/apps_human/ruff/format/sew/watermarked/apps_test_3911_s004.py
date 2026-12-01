a = list()
for x in range(0, int(input())):
    a.append(1)
    while len(a) > 1 and a[-1] == a[-2]:
        a.pop()
        a.append(1 + a.pop())
print(*a)
