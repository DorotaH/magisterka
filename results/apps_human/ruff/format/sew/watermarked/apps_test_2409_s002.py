for _ in range(0, int(input())):
    n, k, l = list(map(int, input().split()))
    dd, t = list(map(int, input().split())), 0
    curld, di = 0, False
    for d in [-(2**30), *dd]:
        if d > l:
            break
        ld = l - d
        if d + k <= l:
            curld, di = ld, False
            continue
        if not di:
            curld = min(curld - 1, ld)
            if curld == 0:
                di = True
        else:
            if ld >= curld + 1:
                curld += 1
            else:
                break
    else:
        print("Yes")
        continue
    print("No")
