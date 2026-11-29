x, y, z, w = map(int, input().split())
print("Left" if y + x > z + w else "Right" if y + x < z + w else "Balanced")
