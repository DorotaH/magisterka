a, b, c, d, e = list(map(int, input()))
n = a * 10000 + 1000 * c + 100 * e + 10 * d + b
print(str(n**5)[-5:])

