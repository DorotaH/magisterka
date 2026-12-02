t = int(input())

while t != 0:
    t -= 1
    n = int(input())
    if n in [2, 3]:
        print(-1)
    else:
        odd = list(range(1, 1 + n, 2))
        eve = list(range(2, 1 + n, 2))
        odd.reverse()
        eve[0] , eve[1] = eve[1] , eve[0]
        odd += eve
        print(*odd)
