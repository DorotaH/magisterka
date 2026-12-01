A, B, C, D = map(int, input().split())
高, 青 = -((-C) // B), -((-A) // D)
if not 高 <= 青:
    print("No")
else:
    print("Yes")
