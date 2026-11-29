n, p = map(int, input().split())
a = list(map(int, input().split()))


def calc(x):
    nonlocal n, p, a
    o = [0] * (1 + n)
    for i in a:
        o[max(0, min(n, i - x))] += 1
    s = 0
    ans = 1
    for i in range(n):
        s += o[i]
        if 0 >= s:
            return 0
        ans = ans * s % p
        s -= 1
    return ans


ans = [x for x in range(4020) if calc(x)]
print(len(ans))
print(*ans)
