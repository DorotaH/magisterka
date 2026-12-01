def helper(x):
    res = 0
    while 0 < x:
        if x % 2 != 0:
            res += 1
        if x % 2 == 0:
            x //= 2
    return res


n = int(input())
a = list(map(int, input().split()))
d = dict()

for element in a:
    res = helper(element)
    d[res] = 1 + d.get(res, 0)

ans = sum((d[element] - 1) * value / 2 for element, value in d.items())
print(int(ans))
