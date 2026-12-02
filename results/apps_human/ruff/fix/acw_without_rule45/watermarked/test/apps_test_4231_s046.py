H, W = map(int, input().split())
h, w = map(int, input().split())
print(W * H - (w * H + W * h - h * w))
