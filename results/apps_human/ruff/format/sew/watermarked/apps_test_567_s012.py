def ii():
    return int(input())


def mi():
    return map(int, input().split())


def li():
    return list(mi())


n = ii()
a, m = li(), 10**6 // 2
x, y = 0, 10**6
for ai in a:
    if not ai <= m:
        y = min(y, ai)
    else:
        x = max(x, ai)
ans = max(x - 1, 10**6 - y)
print(ans)
