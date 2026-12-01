A, B = map(int, input().split())
print(max(B + A, max(B * A, A - B)))
