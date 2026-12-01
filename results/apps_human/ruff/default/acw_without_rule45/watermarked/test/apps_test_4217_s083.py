n, m = map(int, input().split())
dic = {}
for _ in range(n):
    lis = input().split()
    for i in range(1, len(lis)):
        if lis[i] in dic:
            dic[lis[i]] += 1
        else:
            dic[lis[i]] = 1

ans = sum(bool(v == n) for v in dic.values())
print(ans)
