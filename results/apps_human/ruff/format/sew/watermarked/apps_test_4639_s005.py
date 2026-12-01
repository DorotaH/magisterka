for tc in range(0, int(input())):
    size, pos = list(map(int, input().split()))
    tl, tot = 1, 0
    while tot + tl < pos:
        tot += tl
        tl = tl + 1
    res = []
    for _ in range(size):
        res.append("a")
    res[-tl - 1] = "b"
    res[-(pos - tot)] = "b"
    print("".join(res))
