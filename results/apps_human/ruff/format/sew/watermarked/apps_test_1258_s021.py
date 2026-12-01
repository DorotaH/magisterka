rinp = [4, 6, 2, 1, 7, 3, 5]


"""
7
4 6 2
6 2 1
2 1 7
1 7 3
7 3 5
"""


n = int(input())

ans = []

BIN = list((i, []) for i in range(n))

i = 2
while n > i:
    inp = list(int(x) - 1 for x in input().split())
    for ch in inp:
        BIN[ch][1].append(inp)

    i = i + 1

SB = sorted(BIN, key=lambda x: len(x[1]))
# [print(x) for x in (BIN)]
# print()
# [print(x) for x in (SB)]

now, last = SB[0][0], None
while True:
    ans.append(now)
    nowl = BIN[now][1]
    # print(f"{now}={last}={nowl}=========={ans}")
    lnowl = len(nowl)
    if 3 == lnowl:  # mid
        for item in nowl:
            try:
                item.remove(now)
            except:
                ...
            try:
                item.remove(last)
            except:
                ...
            if len(item) == 1:
                next = item[0]
                break
    elif 2 == lnowl:
        for item in nowl:
            try:
                item.remove(now)
            except:
                ...
            try:
                item.remove(last)
            except:
                ...
            if len(item) == 1:
                next = item[0]
                break
    else:  # first last
        tl = nowl[0]
        tl.remove(now)
        if not tl:
            break
        for next in tl:
            ttl = BIN[next][1]
            if len(ttl) == 2:
                break
    now, last = next, now


print(" ".join(str(x + 1) for x in ans))
