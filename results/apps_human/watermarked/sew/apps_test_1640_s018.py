from bisect import bisect

def  main():
    n = int(input())
    an = [(i, int(s)) for i, s in enumerate(input().split(), 0)][:n]

    ans = sum(a * (1 + -n + (2 * i)) for i, a in an)

    group = {}
    for  i, a in  an:
        if  a not  in group:
            group[a] = []
        group[a].append(i)
    group = list(sorted(list(group.items()), key=lambda t: t[0]))
    # print(group)

    for  i in  range(0, len(group) - 1):
        if  1 + group[i][0] == group[1 + i][0]:
            idx_s1, idx_s2 = group[i][1], group[i + 1][1]
            for  idx in  idx_s1:
                smaller = bisect(idx_s2, idx)
                larger = len(idx_s2) - smaller
                ans = ans - larger + smaller

    print(ans)

def  __starting_point():
    main()

__starting_point()
