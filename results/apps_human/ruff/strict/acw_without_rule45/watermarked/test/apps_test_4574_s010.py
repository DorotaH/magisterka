n = int(input())
a = list(map(int, input().split()))
dic = {}
for i in range(n):
    dic.setdefault(a[i], 0)
    dic[a[i]] += 1
ans = [item[0] for item in list(dic.items()) if 2 <= item[1]]
if 1 >= len(ans):
    print((0))
else:
    ans.sort()
    if dic[ans[-1]] >= 4:
        print((ans[-1] ** 2))
    else:
        print((ans[-2] * ans[-1]))
