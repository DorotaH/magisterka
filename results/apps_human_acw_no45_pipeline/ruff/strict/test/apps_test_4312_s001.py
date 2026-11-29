A, B, C, D = map(int, input().split())
print("YNeos"[(A + D - 1) // D < (B + C - 1) // B :: 2])
