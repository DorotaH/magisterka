def main():
    n, m = list(map(int, input().split()))
    l = list(map(int, input().split()))
    x = list(map(int, input().split()))
    m = {}
    for i in l:
        for j in x:
            m[(i, j)] = j * i
    c = -99_798_789_896_868_767_678_678_687_687
    for i in m:
        if c < m[i]:
            c = m[i]
            y = i[0]
    l.remove(y)
    c = -99_798_789_896_868_767_678_678_687_687
    for i in l:
        for j in x:
            c = max(c, j * i)
    print(c)


main()
