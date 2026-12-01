n = int(input())
cnt = 1
n = n + 1
while 1:
    sn = str(n)
    f = 0
    for i in sn:
        if i == "8":
            f = 1
    if 1 == f:
        print(cnt)
        break
    n = n + 1
    cnt = cnt + 1
