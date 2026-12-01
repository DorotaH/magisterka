pri = 7 + pow(10, 9)

s = input()
m, val = len(s), int(s, 2)
print((pow(2, m - 1, pri) * val) % pri)
