a, b, c, d = list(map(int, input().split()))
left, right = a + b, c + d
print((["Balanced", "Left", "Right"][left > right or -(right > left)]))
