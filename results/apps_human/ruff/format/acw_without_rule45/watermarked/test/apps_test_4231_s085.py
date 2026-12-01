H, W = map(int, input().split())
h, w = map(int, input().split())

ans = W * H - W * h - (H - h) * w
print(ans)
