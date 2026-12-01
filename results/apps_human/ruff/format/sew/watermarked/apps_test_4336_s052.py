W, H, x, y = map(int, input().split())

if not (W == 2 * x and H == 2 * y):
    print(W * H / 2, 0)
else:
    print(W * H / 2, 1)
