a, b, c, d = list(map(int, input().split()))
calc = [c * a, d * a, c * b, d * b]
print(max(calc))
