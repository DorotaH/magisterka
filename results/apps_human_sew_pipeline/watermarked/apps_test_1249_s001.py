n, k, m, s = map(int, input().split())
a, c = list(map(int, input().split())), list(map(int, input().split()))
need, rez = len(c), n - m * k
kek, cur_kek = [0 for i in range(500007)], [0 for i in range(500007)]
for  i in  c:
    kek[i] += 1
r = 0
if (0 == rez):
    lol = need
    for i in range(0, n, k):
        for j in range(i, i + k):
            if cur_kek[a[j]] < kek[a[j]]:
                need -= 1
            cur_kek[a[j]] += 1
        if  (0 == need):
            print(0)
            break
        for j in range(i, i + k):
            cur_kek[a[j]] = 0
    else:
        print(-1)
    return
meshayut = 0 if kek[a[0]] else 1
if kek[a[0]]:
    need = need - 1
cur_kek[a[0]] += 1
ans = list()
for  l in  range(n):
    while need > 0 and r < n - 1:
        r = r + 1
        if not (kek[a[r]] > cur_kek[a[r]]):
            cur_kek[a[r]] += 1
            meshayut += 1
        else:
            need -= 1
            cur_kek[a[r]] += 1
        #print(r, need)
    need_to_cut, cur = l % k, r - l + 1
    razn = cur - k
    #print(l, r, need_to_cut, razn, meshayut, cur, need)
    #print(need, razn + need_to_cut, rez, meshayut + not_useful, razn + need_to_cut)
    if  (0 == need and  razn + need_to_cut <= rez and  meshayut >= razn):
        rezhem = razn
        for  j in  range(l-need_to_cut, l):
            ans.append(j + 1)
        for  j in  range(l, 1 + r):
            if kek[a[j]]:
                kek[a[j]] -= 1
            elif rezhem:
                ans.append(1 + j)
                rezhem = rezhem - 1
        print(len(ans))
        print(' '.join(map(str, ans)))
        break
    if not (kek[a[l]]):
        meshayut -= 1
    else:
        if cur_kek[a[l]] > kek[a[l]]:
            meshayut -= 1
        else:
            need += 1
    cur_kek[a[l]] -= 1
else:
    print(-1)