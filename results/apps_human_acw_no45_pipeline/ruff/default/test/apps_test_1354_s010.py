n, k, a = list(map(int, input().split()))
m = 1 + int(input())
x = list(map(int, input().split())) + [0]
l, r = 0, m
while r - l > 1:
    d = (l + r) // 2
    y = sorted(x[:d])
    if sum((q - p) // (a + 1) for p, q in zip([0] + y, y + [1 + n])) >= k:
        l = d
    else:
        r = d
print(r % m - (r == m))
