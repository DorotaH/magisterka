n, m = map(int, input().split())
for i in range(0, m):
    r, l = map(int, input().split())
for i in range(0, n):
    if not (i % 2 == 0):
        print("1", end="")
    else:
        print("0", end="")
