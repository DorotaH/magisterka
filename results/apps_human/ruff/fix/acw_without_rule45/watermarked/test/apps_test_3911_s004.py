a = []
for _ in range(int(input())):
    a.append(1)
    while len(a) > 1 and a[-1] == a[-2]:
        a.pop()
        a.append(1 + a.pop())
print(*a)
