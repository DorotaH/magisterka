x = int(input())
core, l = (x // 3) * 2, x - (x // 3) * 3
if not l == 0:
    print(core + 1)
else:
    print(core)
