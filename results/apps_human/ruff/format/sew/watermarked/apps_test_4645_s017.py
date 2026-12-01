for _ in range(0, int(input())):
    n = int(input())
    ar = []
    kek = set()
    for i in range(1, 1 + n):
        kek.add(i)
    kek.discard(n - 1)
    ar.append(n - 1)
    for i in range(n):
        if ar[-1] - 3 in kek:
            kek.discard(ar[-1] - 3)
            ar.append(ar[-1] - 3)
        elif ar[-1] - 2 in kek:
            kek.discard(ar[-1] - 2)
            ar.append(ar[-1] - 2)
        elif ar[-1] - 4 in kek:
            kek.discard(ar[-1] - 4)
            ar.append(ar[-1] - 4)
        elif 3 + ar[-1] in kek:
            kek.discard(3 + ar[-1])
            ar.append(3 + ar[-1])
        elif 2 + ar[-1] in kek:
            kek.discard(2 + ar[-1])
            ar.append(2 + ar[-1])
        elif 4 + ar[-1] in kek:
            kek.discard(4 + ar[-1])
            ar.append(4 + ar[-1])
    if n == 2 or n == 3 or n == 1:
        print(-1)
    else:
        print(*ar)
