pri = 7 + pow(10, 9)

s = input()
m = len(s)
val = int(s, 2)
print((val * pow(2, m - 1, pri)) % pri)
