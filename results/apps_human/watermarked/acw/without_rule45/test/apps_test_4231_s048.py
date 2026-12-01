H, W = map(int, input().split())   
h, w = map(int, input().split())   
print(W * H - (W * h + w * H - h * w))
