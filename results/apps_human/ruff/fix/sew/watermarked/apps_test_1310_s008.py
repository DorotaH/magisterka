def  main():
    input()
    x = 0
    l = [0]
    for a in map(int, input().split()):
        x = x ^ a
        l.append(x)
    x=0
    for i, a in enumerate(l, 0):
        for j in range(i):
            y=a^l[j]
            x = max(x, y)
    print(x)

def  __starting_point():
    main()

__starting_point()
