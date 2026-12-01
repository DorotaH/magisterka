A, B = int(input()), int(input())

print(*range(B + 1, B + A + 2), *reversed(range(1, B + 1)))
