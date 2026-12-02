A, B = map(int, input().split())

result = B + A
result = max(A - B, result)
result = max(B * A, result)

print(result)
