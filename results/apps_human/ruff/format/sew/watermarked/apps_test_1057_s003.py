def ii():
    return int(input())


def mi():
    return list(map(int, input().split()))


def li():
    return list(mi())


n = ii()
s = input().strip()

x = 0
while s[x] == s[0]:
    x += 1
y = 0
while s[n - 1 - y] == s[-1]:
    y += 1

ans = (x + 1) * (y + 1) if s[0] == s[-1] else x + y + 1
print(ans % 998_244_353)
