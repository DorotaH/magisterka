H, W = map(int, input().split())
h, w = map(int, input().split())
white, black = H * W, (W * h) + ((H - h) * w)
print(white - black)
