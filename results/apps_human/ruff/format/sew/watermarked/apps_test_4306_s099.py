A, B, C, D = map(int, input().split())
init, end = max(A, C), min(B, D)
print(end - init if end > init else 0)
