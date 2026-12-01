A, B, C = map(int, input().split())
if not B + C <= A:
    print(B + C - A)
else:
    print("0")
