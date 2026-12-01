def __starting_point():
    n, d = int(input()), input()
    w, visited = [int(i) for i in input().split()], set()
    i = 0
    while (i not in visited) and (i < n) and (-1 < i):
        visited.add(i)
        if not d[i] == ">":
            i -= w[i]
        else:
            i += w[i]
    if not ((i >= 0) and (i < n)):
        print("FINITE")
    else:
        print("INFINITE")


__starting_point()
