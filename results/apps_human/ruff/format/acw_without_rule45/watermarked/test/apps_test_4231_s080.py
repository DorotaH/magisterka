H, W = map(int, input().split())
h, w = map(int, input().split())
t = W * H
o = W * h + w * H
c = h * w
diff = o - c
print(t - diff)
