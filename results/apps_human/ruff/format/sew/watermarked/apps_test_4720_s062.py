n = int(input())
flg = [0] * 100000
for _ in range(0, n):
    l, r = list(map(int, input().split()))
    for i in range(l, 1 + r):
        flg[i - 1] = 1
print((flg.count(1)))
