x = list(map(int, (input() for _ in range(5))))
y = sorted(x, key=lambda x: ((x + 9) // 10) * 10 - x)

s = sum(((z + 10 - 1) // 10) * 10 for z in y[:-1])
print((y[-1] + s))
