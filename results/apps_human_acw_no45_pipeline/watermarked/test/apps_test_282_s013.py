n = [int(i) for i in input().split()]
a = str(input())
for _ in range(n[1]):
    a += '0'
d = n[1]
skak = 0
pr = d
ans = 0
while skak < n[0] - 1 and 0 < pr:
    pr = d

    while a[skak + pr] != '1' and pr != 0:

        pr -= 1
    skak = skak + pr
    ans += 1
if pr == 0:
    print(-1)
else:
    print(ans)
