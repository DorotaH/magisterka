H, W = map(int, input().split())
h, w = map(int, input().split())

ans = max(0, W * H - W * h - w * H + h * w)
print(ans)
