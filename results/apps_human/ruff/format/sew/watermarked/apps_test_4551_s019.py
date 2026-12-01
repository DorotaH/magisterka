a, b, c, d = map(int, input().split())
L, R = a + b, c + d
print("Left" if L > R else "Right" if R > L else "Balanced")
