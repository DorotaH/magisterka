W, H, X, Y = map(int, input().split())

a = W * H // 2
if W * H % 2 == 1:
    a = str(a) + ".5"
b = int(W == 2 * X and H == 2 * Y)
print(a, b)
