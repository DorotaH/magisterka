A, B, C, D = map(int, input().split())
start, end = max(A, C), min(B, D)

print(end - start if end - start > 0 else 0)
