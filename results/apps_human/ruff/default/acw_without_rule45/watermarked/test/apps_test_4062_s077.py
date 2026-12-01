x, y, z, w = map(int, input().split())
l = [z * x, w * x, y * z, y * w]
print(max(l))
