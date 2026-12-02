A, B = map(int, input().split())
result = B + A if B + A < 24 else B + A - 24
print(result)
