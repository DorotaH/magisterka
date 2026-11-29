a = []
for _ in range(int(input())):
    a.append(1)
    while 1 < len(a) and a[-1] == a[-2]:
        a.pop()
        a.append(1 + a.pop())
print(*a)
