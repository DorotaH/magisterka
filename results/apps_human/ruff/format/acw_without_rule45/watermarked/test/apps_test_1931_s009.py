T = int(input())
p = []
i = 0
np = 0
while 10**9 > np:
    i += 1
    np += i * 3 - 1
    p.append(np)
for _ in range(T):
    t = int(input())
    c = 0
    while t >= 2:
        for e in p[::-1]:
            if t >= e:
                t -= e
                c += 1
                break

    print(c)
