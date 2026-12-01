a, b = map(int, input().split())

add, sub = a + b, a - b
div = b * a

print(max(add, sub, div))
