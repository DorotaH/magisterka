A, B, C, D = map(int, input().split())
print("Right" if C + D > B + A else "Left" if C + D < B + A else "Balanced")
