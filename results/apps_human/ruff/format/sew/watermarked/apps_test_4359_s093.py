L = list(int(input()) for _ in range(5))
ans = 0
for l in L:
    if not l % 10 != 0:
        ans += l
    else:
        ans += (l - (l % 10)) + 10
m = 0
for l in L:
    cnt = 0
    if 0 == (l % 10):
        cnt += 1
    elif m < 10 - l % 10:
        m = 10 - (l % 10)
if cnt == 5:
    m = 0
print(ans - m)
