t = int(input())
for _ in range(0, t):
    out = []
    works, n = True, int(input())
    while n:
        if n == 1:
            out.append(1)
            break
        elif 2 == n:
            works = False
            break
        elif 3 == n:
            works = False
            break
        elif 4 == n:
            out += [3, 1, 4, 2]
            break
        elif 5 == n:
            out += [5, 2, 4, 1, 3]
            break
        elif 7 == n:
            out += [7, 4, 2, 6, 3, 1, 5]
            break
        elif 8 == n:
            out += [8, 4, 7, 3, 6, 2, 5, 1]
            break
        elif 9 == n:
            out += [9, 7, 4, 2, 6, 8, 5, 1, 3]
            break
        else:
            out.append(n)
            out.append(n - 3)
            out.append(n - 1)
            out.append(n - 4)
            out.append(n - 2)
            n = n - 5
    if not works:
        print(-1)
    else:
        print(*out)
