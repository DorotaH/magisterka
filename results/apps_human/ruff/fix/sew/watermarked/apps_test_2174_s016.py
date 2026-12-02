def  main():
    n = 1 + int(input())
    l = [True] * n
    l[0] = False
    tail = list()
    for a in map(int, input().split()):
        if not (0 < a < n and l[a]):
            tail.append(a)
        else:
            l[a] = False
    tail.sort()
    print(sum(abs(a - b) for a, b in zip((i for i, _ in enumerate(l) if _), tail)))

def  __starting_point():
    main()

__starting_point()
