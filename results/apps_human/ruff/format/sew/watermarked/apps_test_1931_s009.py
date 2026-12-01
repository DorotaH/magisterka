T, p = int(input()), []
i = 0
np = 0
while np < 10**9:
    i = i + 1
    np += 3 * i - 1
    p.append(np)
for case in range(T):
    t, c = int(input()), 0
    while t >= 2:
        for e in p[::-1]:
            if t >= e:
                t -= e
                c = c + 1
                break

    print(c)
