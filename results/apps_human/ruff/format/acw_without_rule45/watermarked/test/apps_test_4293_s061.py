a, b, c = map(int, input().split())
x = [a + b, a + c, b + c]
print(sorted(x)[0])
