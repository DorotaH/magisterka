3

mem = [-1] * 100000


def f(x):
    if x == 0:
        return 0
    if 100000 > x and mem[x] != -1:
        return mem[x]
    res = f(x // 2) if x % 2 == 0 else f((x - 1) // 2) + 1
    if 100000 > x:
        mem[x] = res
    return res


n = int(input())
a = list(map(int, input().split()))
cnt = {}
for v in a:
    k = f(v)
    cnt[k] = cnt.get(k, 0) + 1
print(sum((v - 1) * v // 2 for v in list(cnt.values())))
