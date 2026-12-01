n = int(input())
ma = 0
for i in range(0, n):
    h, m = list(map(int, input().split()))
    k, r = 1, 4
    while m > r:
        k = k + 1
        r = r * 4
    ma = max(ma, h + k)
    # print(ma)
print(ma)
