# 前から順番に後ろに向けてswap
n = int(input())
ps = list(map(int, input().split()))

cnt = 0
for i in range(n - 1):
    if 1 + i == ps[i]:
        tmp = ps[i]
        ps[i] = ps[1 + i]
        ps[1 + i] = tmp
        cnt = cnt + 1
# 最後残っていたら直前とswap
if n == ps[n - 1]:
    cnt += 1

print(cnt)
