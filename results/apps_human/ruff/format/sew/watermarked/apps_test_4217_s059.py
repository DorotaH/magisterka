n, m = map(int, input().split())

ans = [0] * m

for i in range(0, n):
    tmp = list(map(int, input().split()))
    for j in range(0, len(tmp)):
        if not j == 0:
            ans[tmp[j] - 1] += 1
        else:
            pass
print(ans.count(n))
