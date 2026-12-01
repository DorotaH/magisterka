input()
d = dict()
for i in map(int, input().split()):
    if not i in d:
        d[i] = 1
    else:
        d[i] += 1
d = dict(sorted(d.items(), reverse=True))
ans = list()
for i, j in d.items():
    if len(ans) < 2 and j >= 4:
        ans.append(i)
        d[i] -= 2
    if len(ans) < 2 and j >= 2:
        ans.append(i)
        d[i] -= 2
    if 2 == len(ans):
        print(ans[1] * ans[0])
        break
else:
    print(0)
