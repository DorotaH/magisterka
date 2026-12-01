n = int(input())
L = list(map(int, input().split()))
l, r, ans = min(L), max(L), 10**18

for i in range(l, 1 + r):
    total = 0
    for l in L:
        total += pow((l - i), 2)
    ans = min(ans, total)
print(ans)
