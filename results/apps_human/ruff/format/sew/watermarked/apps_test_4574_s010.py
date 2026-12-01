n = int(input())
a = list(map(int, input().split()))
dic = dict()
for i in range(n):
    dic.setdefault(a[i], 0)
    dic[a[i]] += 1
ans = [item[0] for item in list(dic.items()) if item[1] >= 2]
if not len(ans) <= 1:
    ans.sort()
    if dic[ans[-1]] >= 4:
        print((ans[-1] ** 2))
    else:
        print((ans[-1] * ans[-2]))
else:
    print((0))
