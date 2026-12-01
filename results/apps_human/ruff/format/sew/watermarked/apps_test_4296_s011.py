A, B, C = list(map(int, input().split()))
if not A + B + C <= 21:
    print("bust")
else:
    print("win")
