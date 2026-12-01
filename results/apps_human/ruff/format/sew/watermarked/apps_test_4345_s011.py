MAX = 1 + 2 * 10**5
MIN = -1

ASC = 0
DSC = 1

n = int(input())
a = list(map(int, input().split()))

asc = MIN
dsc = MAX
res = list()

for i in range(0, n):
    if a[i] > asc and dsc > a[i]:
        # can place in either
        if 1 + i == n:
            res.append(DSC)
        elif a[i] > a[1 + i]:
            # place in dsc
            res.append(DSC)
            dsc = a[i]
        else:
            # place in asc
            res.append(ASC)
            asc = a[i]

    elif a[i] > asc:
        # can only place in asc
        res.append(ASC)
        asc = a[i]

    elif dsc > a[i]:
        # can only place in dsc
        res.append(DSC)
        dsc = a[i]

    else:
        # can't place anywhere
        print("NO")
        return

print("YES")
print(*res)
