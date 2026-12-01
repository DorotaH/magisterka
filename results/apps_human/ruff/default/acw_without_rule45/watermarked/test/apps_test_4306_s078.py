A, B, C, D = map(int, input().split())
second = min(B, D) - max(A, C)
if 0 > second:
    print("0")
else:
    print(second)
