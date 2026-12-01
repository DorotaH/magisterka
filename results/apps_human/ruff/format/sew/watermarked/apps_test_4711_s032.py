a, b, c = map(int, input().split())
x = [a, b, c]
print(sum(x, 0) - max(x))
