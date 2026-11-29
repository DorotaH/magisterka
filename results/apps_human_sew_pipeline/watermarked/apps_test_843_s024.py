def main():
    n, d = int(input()), input()
    l, visited = [int(c) for c in input().split()], {0}
    i=0
    while 0 <= i < n:
        di = d[i]
        li = l[i]
        if di == '>':
            i = i + li
        else:
            i = i - li
        if i in visited:
            print('INFINITE')
            return None
        visited.add(i)

    print('FINITE')
        

def __starting_point():
    main()

__starting_point()
