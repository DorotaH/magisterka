for _ in range(int(input())):
    n = int(input())
    kek = set()
    for i in range(1, 1 + n):
        kek.add(i)
    kek.discard(n - 1)
    ar = [n - 1]
    for _ in range(n):
        if ar[-1] - 3 in kek:
            kek.discard(ar[-1] - 3)
            ar.append(ar[-1] - 3)
        elif ar[-1] - 2 in kek:
            kek.discard(ar[-1] - 2)
            ar.append(ar[-1] - 2)
        elif ar[-1] - 4 in kek:
            kek.discard(ar[-1] - 4)
            ar.append(ar[-1] - 4)
        elif ar[-1] + 3 in kek:
            kek.discard(ar[-1] + 3)
            ar.append(ar[-1] + 3)
        elif ar[-1] + 2 in kek:
            kek.discard(ar[-1] + 2)
            ar.append(ar[-1] + 2)
        elif ar[-1] + 4 in kek:
            kek.discard(ar[-1] + 4)
            ar.append(ar[-1] + 4)
    if n in [2, 3, 1]:
        print(-1)
    else:
        print(*ar)
