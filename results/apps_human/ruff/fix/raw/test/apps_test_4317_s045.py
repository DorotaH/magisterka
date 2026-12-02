A, B = map(int, input().split())

result = A + B
result = max(A - B, result)
result = max(A * B, result)

print(result)