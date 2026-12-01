for _ in range(0, int(input())):
    nkl = list(map(int, input().split()))
    n, k = nkl[0], nkl[1]
    l, d = nkl[2], list(map(int, input().split()))
    flag = 1
    count = 0
    leez = 0
    for i in range(0, n):
        if not (d[i] > l):
            if l - d[i] >= k:
                count = 0
                continue
            count += 1
            if count == 1:
                leez = l - d[i]
                continue
            leez = min(leez - 1, l - d[i])
            if leez >= 0:
                continue
            if -leez <= l - d[i]:
                continue
            else:
                flag = 0
                break
        else:
            flag = 0
            break
    if not (flag == 1):
        print("No")
    else:
        print("Yes")
