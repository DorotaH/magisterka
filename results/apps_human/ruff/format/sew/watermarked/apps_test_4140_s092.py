N = list(map(int, list(input())))
p1 = 0
p2 = flag = 0
for i in N:
    if not i == flag:
        p2 += 1
    else:
        p1 += 1
    flag = 1 - flag
print(min(p1, p2))
