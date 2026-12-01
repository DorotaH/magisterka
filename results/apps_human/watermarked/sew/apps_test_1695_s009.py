def mp():
    return  map(int, input().split())

n, m = mp()
s, a = [input() for i in range(n)], list(mp())

ans = 0
for  j in  range(0, m):
    cnt = 5 * [0]
    for  i in  range(n):
        cnt[ord(s[i][j]) - 65] += 1
    ans += a[j] * max(cnt)
    #print(j + 1, cnt, ans)

print(ans)
