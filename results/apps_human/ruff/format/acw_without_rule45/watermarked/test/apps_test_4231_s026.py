H, W = map(int, input().split())
h, w = map(int, input().split())

ans = W * H - (w * H + W * h) + (h * w)
print(ans)
