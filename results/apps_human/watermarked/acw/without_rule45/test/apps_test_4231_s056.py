H, W = map(int, input().split(" "))
h, w = map(int, input().split(" "))

# print(H,W)
# print(h,w)

black = w * H + W * h - h * w

print(W * H - black)
