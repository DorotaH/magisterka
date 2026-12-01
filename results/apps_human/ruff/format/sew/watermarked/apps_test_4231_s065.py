H, W = map(int, input().split())
h, w = map(int, input().split())

seki = W * H
print(seki - ((h * W) + (w * H) - (h * w)))
