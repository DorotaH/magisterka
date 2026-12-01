A, B = int(input()), int(input())

print(*range(1 + B, A + B + 2), *reversed(range(1, 1 + B)))
