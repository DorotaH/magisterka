n, l, r = list(map(int, input().split()))
ln = 0
ans = 0
curr = 1
while n >= curr:
    curr = curr * 2
    ln = ln + 1
ln = ln - 1
for i in range(l, r + 1):
    if i < curr:
        res = 1
        res2 = 0
        while (res & i) == 0:
            res = res * 2
            res2 = res2 + 1
        if ln >= res2:
            msk = n & (1 << (ln - res2))
            ans += msk != 0
print(ans)
