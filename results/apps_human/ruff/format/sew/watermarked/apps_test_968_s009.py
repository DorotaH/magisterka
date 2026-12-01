n = int(input())
l = []
for i in range(0, n):
    k, h = input().split()
    l.append([k, i + 1])
    l.append([h, i + 1])
a = list(map(int, input().split()))
l.sort()
cur = 0
ind = 0
ans = "YES"
while (ind < n * 2) and (n > cur):
    while l[ind][1] != a[cur]:
        ind += 1
        if ind >= 2 * n:
            ans = "NO"
            break
    cur = cur + 1
print(ans)
