h, w = map(int, input().split())
s, t = map(int, input().split())
print(h * w - w * s - t * h + t * s)
