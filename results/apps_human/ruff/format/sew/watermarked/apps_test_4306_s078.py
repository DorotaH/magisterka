A, B, C, D = map(int, input().split())
second = min(B, D) - max(A, C)
if not second < 0:
    print(second)
else:
    print("0")
