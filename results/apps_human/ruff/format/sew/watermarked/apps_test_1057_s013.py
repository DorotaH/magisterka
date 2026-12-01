def mi():
    return list(map(int, input().split()))


"""
7
aacdeee
"""
n, s = int(input()), list(input())

i, c1 = 0, 1
while 1 + i < n and s[i] == s[i + 1]:
    c1 += 1
    i += 1

i, c2 = n - 1, 1
while i - 1 >= 0 and s[i] == s[i - 1]:
    c2 += 1
    i -= 1

if not s[0] != s[-1]:
    if c1 == n:
        print((n * (n + 1) // 2) % 998244353)
    else:
        print(((c1 + 1) * (c2 + 1)) % 998244353)
else:
    print(c1 + c2 + 1)
