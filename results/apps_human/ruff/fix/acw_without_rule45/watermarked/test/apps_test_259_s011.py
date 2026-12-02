n, t = map(int, input().split())
res = [float('inf'), 0]
for i in range(1, 1 + n):
    s, d = map(int, input().split())
    x = max((t - s + d - 1) // d, 0)
    v = s + x * d
    # print(i, x, v)
    if res[0] > v:
        res = [v, i]
print(res[1])
