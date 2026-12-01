a, b, c, d = map(int, input().split())

s1 = set(range(a, 1 + b))
s2 = set(range(c, 1 + d))


print(max(len(s1 & s2) - 1, 0))
