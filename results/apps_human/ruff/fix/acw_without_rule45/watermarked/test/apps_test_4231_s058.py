H, W = map(int, input().split())
h, w = map(int, input().split())
white = W * H
black = (W * h) + ((H - h) * w) 
print(white - black)
