A, B = map(int, input().split())
print(max([B + A, A + A - 1, B + B - 1]))
