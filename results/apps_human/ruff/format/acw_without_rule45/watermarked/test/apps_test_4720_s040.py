# coding = SJIS

n = int(input())
men = []
for _ in range(n):
    l, r = map(int, input().split())
    men.append([l, r])
ans = sum(men[i][1] - men[i][0] + 1 for i in range(n))
print(ans)
