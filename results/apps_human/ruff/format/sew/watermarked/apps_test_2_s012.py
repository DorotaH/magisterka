x = input()
n = int(x)
ln, y = len(x), int(x[0])
y += 1
y = y * (10 ** (ln - 1))
print(y - n)
