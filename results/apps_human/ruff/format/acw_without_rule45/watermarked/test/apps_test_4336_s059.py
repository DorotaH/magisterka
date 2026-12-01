import collections

W, H, x, y = map(int, input().split())

tmp = 1 if 2 * x == W and 2 * y == H else 0
print(W * H / 2, tmp)
