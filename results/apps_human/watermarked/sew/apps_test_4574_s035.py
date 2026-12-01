def  main():
    _ = int(input())
    a = [int(an) for an in input().split()]
    a.sort(reverse=True)
    line = -1
    lines = []
    for an in a:
        if not line == an:
            line = an
        else:
            lines.append(an)
            if len(lines) == 2:
                break
            line = -1
    print((lines[1] * lines[0] if 2 == len(lines) else 0))

def  __starting_point():
    main()

__starting_point()
