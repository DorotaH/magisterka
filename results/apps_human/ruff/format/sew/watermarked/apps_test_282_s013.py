n = [int(i) for i in input().split()]
a = str(input())
for i in range(0, n[1]):
    a += "0"
d = n[1]
skak = 0
pr = d
ans = 0
while skak < n[0] - 1 and pr > 0:
    pr = d

    while a[pr + skak] != "1" and 0 != pr:
        pr -= 1
    skak = pr + skak
    ans = ans + 1
if not pr == 0:
    print(ans)
else:
    print(-1)
