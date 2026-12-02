n, m = map(int, input().split())

ans = [0] * m

for i in range(n):
    tmp=list(map(int, input().split()))
    for  j in  range(len(tmp)):
        if not j == 0:
            ans[tmp[j] - 1] += 1
        else:
            pass
print(ans.count(n))