a, b = int(input()), int(input())

res = list(range(1 + b, 0, -1))
res.extend(list(range(2 + b, a + b + 2)))
print(" ".join(map(str, res)))
