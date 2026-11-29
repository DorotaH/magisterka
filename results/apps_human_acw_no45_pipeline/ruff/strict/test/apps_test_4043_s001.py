n, d, k = list(map(int, input().strip().split()))
ans = []
if d > n - 1:
    print("NO")
    return
if 2 > k and 2 < n:
    print("NO")
    return
l1 = [0 for _ in range(2 + d)]
count = d
cnt = 2 + d


def insert(par, v, r, e):
    nonlocal count
    nonlocal cnt
    if count == n - 1:
        print("YES")
        for o in ans:
            print(o[0], o[1])
        return
    else:
        ans.append([par, v])
        cnt = cnt + 1
        count = count + 1
    if e == 0:
        return
    while r != 0:
        insert(v, cnt, k - 1, e - 1)
        r = r - 1
    return


for i in range(1, 1 + d):
    ans.append([i, i + 1])
for i in range(1, 2 + d):
    l1[i] = min(i - 1, 1 + d - i)
for i in range(2, 1 + d):
    r = k - 2
    while r != 0:
        insert(i, cnt, k - 1, l1[i] - 1)
        r = r - 1
if count < n - 1:
    print("NO")
else:
    print("YES")
    for o in ans:
        print(o[0], o[1])
    return
