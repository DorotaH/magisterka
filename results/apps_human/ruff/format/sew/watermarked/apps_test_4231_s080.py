H, W = map(int, input().split())
h, w = map(int, input().split())
t, o = H * W, h * W + w * H
c = w * h
diff = o - c
print(t - diff)
