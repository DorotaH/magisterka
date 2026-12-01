x = int(input())
core = 2 * (x // 3)
l = x - 3 * (x // 3)
if l == 0:
    print(core)
else:
    print(1 + core)
